import argparse
import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import star_lists  # noqa: E402
from star_lists import GitHubGraphQL, GraphQLError  # noqa: E402

TOKEN = "ghp_secret_test_token_value"


class FakeResponse:
    def __init__(self, data=None, errors=None, status=200, headers=None):
        self.status_code = status
        self.headers = {"X-OAuth-Scopes": "user", **(headers or {})}
        self._body = {"data": data}
        if errors:
            self._body["errors"] = errors
        self.text = str(self._body)

    def json(self):
        return self._body


class FakeGitHub:
    """Answers the script's queries from in-memory lists and repos, records mutations."""

    def __init__(self, lists, repos, page_size=2, short_read=None):
        # lists: {list_id: (name, [repo_id, ...])}; repos: {"owner/name": (id, starred)}
        self.lists = {k: [v[0], list(v[1])] for k, v in lists.items()}
        self.repos = repos
        self.page_size = page_size
        self.short_read = short_read  # list id whose last page is dropped on the first read only
        self.hidden = {}  # list id -> repo ids counted in totalCount but never returned
        self.reads = {}
        self.mutations = []
        self.headers = {}

    def post(self, url, json, timeout):
        q, v = json["query"], json["variables"]
        if "createUserList" in q:
            self.mutations.append(("create", v["name"]))
            self.lists["L_new"] = [v["name"], []]
            return FakeResponse({"createUserList": {"list": {"id": "L_new", "name": v["name"]}}})
        if "updateUserListsForItem" in q:
            self.mutations.append(("update", v["itemId"], tuple(sorted(v["listIds"]))))
            for lid, (_, items) in self.lists.items():
                if v["itemId"] in items:
                    items.remove(v["itemId"])
            for lid in v["listIds"]:
                self.lists[lid][1].append(v["itemId"])
            return FakeResponse({"updateUserListsForItem": {"lists": [
                {"id": lid, "name": self.lists[lid][0]} for lid in v["listIds"]]}})
        if "lists(first:" in q:
            nodes = [{"id": lid, "name": name, "items": {"totalCount": len(items)}}
                     for lid, (name, items) in self.lists.items()]
            return FakeResponse({"viewer": {"login": "me", "lists": {
                "totalCount": len(nodes), "pageInfo": {"hasNextPage": False, "endCursor": None},
                "nodes": nodes}}})
        if "node(id:" in q:
            items = self.lists[v["id"]][1]
            start = int(v["after"] or 0)
            page = items[start:start + self.page_size]
            more = start + self.page_size < len(items)
            if not more:
                self.reads[v["id"]] = self.reads.get(v["id"], 0) + 1
                if self.short_read == v["id"] and self.reads[v["id"]] == 1:
                    page = []
            return FakeResponse({"node": {"items": {
                "totalCount": len(items) + len(self.hidden.get(v["id"], [])),
                "pageInfo": {"hasNextPage": more, "endCursor": str(start + self.page_size)},
                "nodes": [{"id": rid, "nameWithOwner": rid} for rid in page]}}})
        if "repository(" in q:
            data, errors = {}, []
            j = 0
            while f"o{j}" in v:
                name = f"{v[f'o{j}']}/{v[f'n{j}']}"
                if name in self.repos:
                    rid, starred = self.repos[name]
                    data[f"r{j}"] = {"id": rid, "nameWithOwner": name, "viewerHasStarred": starred}
                else:
                    data[f"r{j}"] = None
                    errors.append({"type": "NOT_FOUND", "message": f"Could not resolve {name}"})
                j += 1
            return FakeResponse(data, errors)
        raise AssertionError(f"unexpected query: {q}")


def run(fake, argv, capsys=None):
    gql = GitHubGraphQL(TOKEN, session=fake, sleep=lambda s: None)
    args = argparse.Namespace(**{
        "list": "Virtualization", "create": True, "description": None, "apply": False,
        "token_stdin": False, **argv})
    return star_lists.cmd_add(args, gql)


@pytest.fixture
def repos_file(tmp_path):
    path = tmp_path / "repos.txt"
    path.write_text("# header\nowner/vm-a  # a comment\nowner/vm-b\n\nowner/gone\nowner/unstarred\n"
                    "Owner/VM-A\n")
    return path


def make_fake(**kw):
    lists = {"L_dev": ("Devops", ["R_a", "R_x"]), "L_apple": ("Apple", ["R_a", "R_b"])}
    repos = {"owner/vm-a": ("R_a", True), "owner/vm-b": ("R_b", True),
             "owner/unstarred": ("R_u", False)}
    return FakeGitHub(lists, repos, **kw)


def test_read_repos_file_skips_comments_and_case_duplicates(repos_file):
    assert star_lists.read_repos_file(repos_file) == [
        "owner/vm-a", "owner/vm-b", "owner/gone", "owner/unstarred"]


def test_read_repos_file_rejects_bad_lines(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("owner/ok\nnot a repo\n")
    with pytest.raises(ValueError, match="line 2"):
        star_lists.read_repos_file(path)


def test_dry_run_makes_no_mutations(repos_file, capsys):
    fake = make_fake()
    assert run(fake, {"repos_file": repos_file}) == 0
    assert fake.mutations == []
    out = capsys.readouterr().out
    assert "will be created" in out
    assert "to add: 2" in out and "not found: 1" in out and "not starred (skipped): 1" in out
    assert "Dry run" in out


def test_apply_creates_list_and_keeps_existing_memberships(repos_file):
    fake = make_fake()
    assert run(fake, {"repos_file": repos_file, "apply": True}) == 0
    assert fake.mutations[0] == ("create", "Virtualization")
    updates = {m[1]: set(m[2]) for m in fake.mutations[1:]}
    assert updates == {"R_a": {"L_dev", "L_apple", "L_new"}, "R_b": {"L_apple", "L_new"}}
    assert "R_x" in fake.lists["L_dev"][1]  # untouched repo keeps its list


def test_repos_already_in_target_are_skipped(repos_file):
    fake = make_fake()
    fake.lists["L_virt"] = ["Virtualization", ["R_a"]]
    assert run(fake, {"repos_file": repos_file, "apply": True}) == 0
    assert fake.mutations == [("update", "R_b", ("L_apple", "L_virt"))]


def test_unstable_list_read_refuses_to_write(repos_file):
    fake = make_fake(short_read="L_dev", page_size=1)
    with pytest.raises(GraphQLError, match="refusing"):
        run(fake, {"repos_file": repos_file, "apply": True})
    assert fake.mutations == []


def test_stable_hidden_items_are_accepted(repos_file):
    fake = make_fake()
    fake.hidden["L_dev"] = ["R_private"]
    messages = []
    sink = star_lists.logger.add(messages.append, level="WARNING")
    try:
        assert run(fake, {"repos_file": repos_file, "apply": True}) == 0
    finally:
        star_lists.logger.remove(sink)
    assert any("not visible to this token" in m for m in messages)
    updates = {m[1]: set(m[2]) for m in fake.mutations if m[0] == "update"}
    assert updates["R_a"] == {"L_dev", "L_apple", "L_new"}


def test_create_blocked_at_list_cap(repos_file):
    fake = make_fake()
    for i in range(star_lists.MAX_LISTS - len(fake.lists)):
        fake.lists[f"L{i}"] = [f"List {i}", []]
    with pytest.raises(SystemExit, match="limit"):
        run(fake, {"repos_file": repos_file, "apply": True})
    assert fake.mutations == []


def test_missing_list_without_create_stops(repos_file):
    fake = make_fake()
    with pytest.raises(SystemExit, match="--create"):
        run(fake, {"repos_file": repos_file, "create": False})


def test_first_mutation_failure_stops(repos_file):
    fake = make_fake()
    fake.lists["L_virt"] = ["Virtualization", []]
    original = fake.post

    def post(url, json, timeout):
        if "updateUserListsForItem" in json["query"]:
            return FakeResponse(None, [{"type": "FORBIDDEN", "message": "Resource not accessible"}])
        return original(url, json, timeout)

    fake.post = post
    with pytest.raises(SystemExit, match="'user' scope"):
        run(fake, {"repos_file": repos_file, "apply": True})


def test_token_is_never_printed(repos_file, capsys):
    fake = make_fake()
    run(fake, {"repos_file": repos_file, "apply": True})
    captured = capsys.readouterr()
    assert TOKEN not in captured.out and TOKEN not in captured.err


def test_read_token_from_stdin(monkeypatch):
    monkeypatch.setattr(sys, "stdin", io.StringIO(TOKEN + "\n"))
    assert star_lists.read_token(from_stdin=True) == TOKEN


def test_read_token_without_tty_or_flag_refuses(monkeypatch):
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    with pytest.raises(SystemExit, match="--token-stdin"):
        star_lists.read_token(from_stdin=False)


def test_http_401_is_reported_without_token(repos_file):
    class Unauthorized:
        headers = {}

        def post(self, url, json, timeout):
            return FakeResponse(None, status=401)

    gql = GitHubGraphQL(TOKEN, session=Unauthorized(), sleep=lambda s: None)
    with pytest.raises(GraphQLError) as exc:
        gql.query("query { viewer { login } }")
    assert "401" in str(exc.value) and TOKEN not in str(exc.value)


# --- merge and rename ----------------------------------------------------------------------

def add_delete_support(fake):
    original = fake.post

    def post(url, json, timeout):
        q, v = json["query"], json["variables"]
        if "deleteUserList" in q:
            fake.mutations.append(("delete", v["listId"]))
            del fake.lists[v["listId"]]
            return FakeResponse({"deleteUserList": {"clientMutationId": None}})
        if "updateUserList(" in q:
            fake.mutations.append(("rename", v["listId"], v["name"], v["description"]))
            fake.lists[v["listId"]][0] = v["name"]
            return FakeResponse({"updateUserList": {"list": {"id": v["listId"], "name": v["name"]}}})
        return original(url, json, timeout)

    fake.post = post
    return fake


def run_cmd(fake, cmd, **argv):
    gql = GitHubGraphQL(TOKEN, session=fake, sleep=lambda s: None)
    args = argparse.Namespace(**{"apply": False, "token_stdin": False, **argv})
    return star_lists.COMMANDS[cmd](args, gql)


def merge_fake():
    lists = {"L_dev": ("Devops", ["R_a", "R_x"]), "L_sls": ("Serverless", ["R_a", "R_b", "R_c"]),
             "L_aws": ("AWS", ["R_c"])}
    return add_delete_support(FakeGitHub(lists, {}))


def test_merge_dry_run_makes_no_mutations(capsys):
    fake = merge_fake()
    assert run_cmd(fake, "merge", source="serverless", into="devops", keep_source=False) == 0
    assert fake.mutations == []
    out = capsys.readouterr().out
    assert "to add: 2, already in 'Devops': 1" in out


def test_merge_adds_keeping_other_lists_then_deletes_source():
    fake = merge_fake()
    assert run_cmd(fake, "merge", source="Serverless", into="Devops", keep_source=False,
                   apply=True) == 0
    updates = {m[1]: set(m[2]) for m in fake.mutations if m[0] == "update"}
    assert updates == {"R_b": {"L_sls", "L_dev"}, "R_c": {"L_sls", "L_aws", "L_dev"}}
    assert fake.mutations[-1] == ("delete", "L_sls")
    assert sorted(fake.lists["L_dev"][1]) == ["R_a", "R_b", "R_c", "R_x"]


def test_merge_keep_source_does_not_delete():
    fake = merge_fake()
    run_cmd(fake, "merge", source="Serverless", into="Devops", keep_source=True, apply=True)
    assert not any(m[0] == "delete" for m in fake.mutations)


def test_merge_does_not_delete_source_after_a_failure():
    fake = merge_fake()
    original = fake.post
    calls = {"n": 0}

    def post(url, json, timeout):
        if "updateUserListsForItem" in json["query"]:
            calls["n"] += 1
            if calls["n"] == 2:
                return FakeResponse(None, [{"type": "INTERNAL", "message": "boom"}])
        return original(url, json, timeout)

    fake.post = post
    assert run_cmd(fake, "merge", source="Serverless", into="Devops", keep_source=False,
                   apply=True) == 1
    assert "L_sls" in fake.lists


def test_merge_same_list_refused():
    with pytest.raises(SystemExit, match="same list"):
        run_cmd(merge_fake(), "merge", source="Devops", into="devops", keep_source=False)


def test_rename_keeps_description():
    fake = merge_fake()
    original = fake.post

    def post(url, json, timeout):
        resp = original(url, json, timeout)
        if "lists(first:" in json["query"]:
            for node in resp._body["data"]["viewer"]["lists"]["nodes"]:
                node["description"] = "AWS things"
        return resp

    fake.post = post
    assert run_cmd(fake, "rename", list="aws", to="Cloud", apply=True) == 0
    assert fake.mutations == [("rename", "L_aws", "Cloud", "AWS things")]


def test_rename_refuses_existing_name_and_pipe():
    with pytest.raises(SystemExit, match="already exists"):
        run_cmd(merge_fake(), "rename", list="AWS", to="devops")
    with pytest.raises(SystemExit, match="'\\|'"):
        run_cmd(merge_fake(), "rename", list="AWS", to="A|B")


def test_add_dry_run_at_cap_shows_plan_and_warns(repos_file, capsys):
    fake = make_fake()
    for i in range(star_lists.MAX_LISTS - len(fake.lists)):
        fake.lists[f"L{i}"] = [f"List {i}", []]
    assert run(fake, {"repos_file": repos_file}) == 0
    out = capsys.readouterr().out
    assert "to add: 2" in out and "WARNING" in out
    assert fake.mutations == []
