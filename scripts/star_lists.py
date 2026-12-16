"""Change GitHub star lists through the GraphQL API: add repos, merge lists, rename a list.

GitHub has no REST API for star lists. The GraphQL mutation that changes a repo's lists,
``updateUserListsForItem``, REPLACES the repo's whole list membership, so this script first
reads every list's members and sends each repo's existing lists plus the new one. If that
read is incomplete for any list, it refuses to write.

Dry run by default: it reads your lists and prints what it would change. Pass ``--apply``
to make the changes.

Token: a classic token with the ``user`` scope (list mutations are reported to reject
fine-grained tokens; see issue #36). It is never read from the environment, a file or the
command line, and never printed or logged. Give it one of two ways:

* run in a terminal: you are prompted for it, without echo;
* pipe it: ``pbpaste | uv run python scripts/star_lists.py add ... --token-stdin``.

Commands (each is a dry run unless --apply is given):

    # Move Serverless's repos into Devops, then delete Serverless
    uv run python scripts/star_lists.py merge --from Serverless --into Devops
    # Rename a list, keeping its description
    uv run python scripts/star_lists.py rename --list "Apple and M1 virtualization" --to macOS
    # Add the repos in a file to a list, creating it if needed
    uv run python scripts/star_lists.py add --list Virtualization --create \\
        --repos-file data/star-lists/virtualization.txt
"""

import argparse
import getpass
import re
import sys
import time

import requests
from loguru import logger

GRAPHQL_URL = "https://api.github.com/graphql"
MAX_LISTS = 32  # GitHub's reported cap (community reports; not in GitHub's docs)
PAGE_SIZE = 100
LOOKUP_BATCH = 50
MUTATION_DELAY = 1.0  # seconds between mutations, per GitHub's secondary rate-limit advice
MAX_RETRIES = 3
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class GraphQLError(Exception):
    pass


class GitHubGraphQL:
    """Minimal GraphQL client. Holds the token only in the session's headers."""

    def __init__(self, token, session=None, sleep=time.sleep):
        self.session = session or requests.Session()
        self.session.headers.update({
            "Authorization": f"bearer {token}",
            "User-Agent": "star-lists-script",
        })
        self.sleep = sleep
        self.scopes = None

    def query(self, query, variables=None, allow_not_found=False):
        """Run a query and return its data.

        With allow_not_found, errors that are all of type NOT_FOUND (a repository that
        doesn't exist) are ignored; the matching fields come back as null.
        """
        for attempt in range(MAX_RETRIES + 1):
            resp = self.session.post(GRAPHQL_URL, json={"query": query, "variables": variables or {}},
                                     timeout=60)
            if "X-OAuth-Scopes" in resp.headers:
                self.scopes = [s.strip() for s in resp.headers["X-OAuth-Scopes"].split(",") if s.strip()]
            if resp.status_code in (403, 429, 502, 503) and attempt < MAX_RETRIES:
                wait = int(resp.headers.get("Retry-After", 0) or 0) or 10 * (attempt + 1)
                logger.warning(f"HTTP {resp.status_code}; retrying in {wait}s")
                self.sleep(min(wait, 120))
                continue
            if resp.status_code == 401:
                raise GraphQLError("HTTP 401: the token was rejected (wrong, expired or revoked)")
            if resp.status_code != 200:
                raise GraphQLError(f"HTTP {resp.status_code}: {resp.text[:300]}")
            body = resp.json()
            errors = body.get("errors") or []
            if errors and allow_not_found and body.get("data") is not None and all(
                    e.get("type") == "NOT_FOUND" for e in errors):
                return body["data"]
            if errors:
                raise GraphQLError("; ".join(e.get("message", str(e)) for e in body["errors"]))
            return body["data"]
        raise GraphQLError("gave up after retries")


# --- reading -------------------------------------------------------------------------------

LISTS_QUERY = """
query($after: String) {
  viewer {
    login
    lists(first: 100, after: $after) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { id name description items { totalCount } }
    }
  }
}"""

LIST_ITEMS_QUERY = """
query($id: ID!, $after: String) {
  node(id: $id) {
    ... on UserList {
      items(first: 100, after: $after) {
        totalCount
        pageInfo { hasNextPage endCursor }
        nodes { ... on Repository { id nameWithOwner } }
      }
    }
  }
}"""


def get_lists(gql):
    """Return (login, [{id, name, count}]) for the token's owner."""
    lists, after, login = [], None, None
    while True:
        data = gql.query(LISTS_QUERY, {"after": after})["viewer"]
        login = data["login"]
        page = data["lists"]
        lists += [{"id": n["id"], "name": n["name"], "description": n.get("description"),
                   "count": n["items"]["totalCount"]} for n in page["nodes"]]
        if not page["pageInfo"]["hasNextPage"]:
            return login, lists
        after = page["pageInfo"]["endCursor"]


def get_memberships(gql, lists):
    """Return (repo id -> set of list ids, repo id -> owner/name), reading every list's items.

    updateUserListsForItem drops any membership it isn't sent, so every visible item must be
    read. A list's totalCount can include repos the token can't see (private repos, when the
    token has no 'repo' scope, or deleted ones). Those are safe to skip: a repo the token
    can't see can't be looked up or updated either. To tell them apart from a read that
    missed something, a list that comes up short is read a second time; the result is
    accepted only if both reads return the same repos and count. Otherwise it raises.
    """
    members, repo_names = {}, {}
    for i, lst in enumerate(lists, 1):
        found, total = read_list_items(gql, lst["id"])
        hidden = total - len(found)
        if hidden:
            again, total_again = read_list_items(gql, lst["id"])
            if again.keys() != found.keys() or total_again != total or hidden < 0:
                raise GraphQLError(f"list {lst['name']!r}: two reads disagree ({len(found)} and "
                                   f"{len(again)} of {total}/{total_again} items); refusing to "
                                   "continue, since a missed membership would be removed")
            logger.warning(f"list {lst['name']!r}: {hidden} of {total} items not visible to this "
                           "token (private or deleted repos); this run can't change them")
        for rid, name in found.items():
            members.setdefault(rid, set()).add(lst["id"])
            repo_names[rid] = name
        logger.info(f"read list {i}/{len(lists)}: {lst['name']} ({len(found)} repos)")
    return members, repo_names


def read_list_items(gql, list_id):
    """Return ({repo id: owner/name}, totalCount) for one list."""
    found, after = {}, None
    while True:
        items = gql.query(LIST_ITEMS_QUERY, {"id": list_id, "after": after})["node"]["items"]
        for node in items["nodes"]:
            if node and node.get("id"):
                found[node["id"]] = node.get("nameWithOwner", node["id"])
        if not items["pageInfo"]["hasNextPage"]:
            return found, items["totalCount"]
        after = items["pageInfo"]["endCursor"]


def lookup_repos(gql, names):
    """Resolve owner/name strings to {name: {id, nameWithOwner, starred}} (None if missing)."""
    found = {}
    for start in range(0, len(names), LOOKUP_BATCH):
        batch = names[start:start + LOOKUP_BATCH]
        parts, variables, decls = [], {}, []
        for j, name in enumerate(batch):
            owner, repo = name.split("/", 1)
            variables[f"o{j}"], variables[f"n{j}"] = owner, repo
            decls += [f"$o{j}: String!", f"$n{j}: String!"]
            parts.append(f"r{j}: repository(owner: $o{j}, name: $n{j}) "
                         "{ id nameWithOwner viewerHasStarred }")
        query = f"query({', '.join(decls)}) {{ {' '.join(parts)} }}"
        data = gql.query(query, variables, allow_not_found=True)
        for j, name in enumerate(batch):
            node = data.get(f"r{j}")
            found[name] = None if node is None else {
                "id": node["id"], "nameWithOwner": node["nameWithOwner"],
                "starred": node["viewerHasStarred"]}
    return found


# --- writing -------------------------------------------------------------------------------

CREATE_LIST_MUTATION = """
mutation($name: String!, $description: String) {
  createUserList(input: {name: $name, description: $description, isPrivate: false}) {
    list { id name }
  }
}"""

UPDATE_ITEM_MUTATION = """
mutation($itemId: ID!, $listIds: [ID!]!) {
  updateUserListsForItem(input: {itemId: $itemId, listIds: $listIds}) {
    lists { id name }
  }
}"""


UPDATE_LIST_MUTATION = """
mutation($listId: ID!, $name: String!, $description: String) {
  updateUserList(input: {listId: $listId, name: $name, description: $description}) {
    list { id name }
  }
}"""

DELETE_LIST_MUTATION = """
mutation($listId: ID!) {
  deleteUserList(input: {listId: $listId}) { clientMutationId }
}"""


def rename_list(gql, list_id, name, description):
    return gql.query(UPDATE_LIST_MUTATION, {"listId": list_id, "name": name,
                                            "description": description})["updateUserList"]["list"]


def delete_list(gql, list_id):
    gql.query(DELETE_LIST_MUTATION, {"listId": list_id})


def create_list(gql, name, description):
    return gql.query(CREATE_LIST_MUTATION, {"name": name, "description": description})[
        "createUserList"]["list"]


def set_item_lists(gql, item_id, list_ids):
    result = gql.query(UPDATE_ITEM_MUTATION, {"itemId": item_id, "listIds": sorted(list_ids)})
    return {lst["id"] for lst in result["updateUserListsForItem"]["lists"]}


# --- planning ------------------------------------------------------------------------------

def read_repos_file(path):
    """Return owner/repo names from a file: one per line, '#' starts a comment."""
    names, bad = [], []
    with open(path) as f:
        for n, line in enumerate(f, 1):
            entry = line.split("#", 1)[0].strip()
            if not entry:
                continue
            if REPO_RE.match(entry):
                names.append(entry)
            else:
                bad.append(f"line {n}: {entry}")
    if bad:
        raise ValueError("not owner/repo: " + ", ".join(bad))
    seen, unique = set(), []
    for name in names:
        if name.lower() not in seen:
            seen.add(name.lower())
            unique.append(name)
    return unique


def plan_additions(names, resolved, members, target_id):
    """Sort repos into to_add / already / missing / unstarred.

    to_add holds (name, repo, current_list_ids).
    """
    plan = {"to_add": [], "already": [], "missing": [], "unstarred": []}
    for name in names:
        repo = resolved.get(name)
        if repo is None:
            plan["missing"].append(name)
            continue
        if not repo["starred"]:
            plan["unstarred"].append(name)
            continue
        current = members.get(repo["id"], set())
        if target_id is not None and target_id in current:
            plan["already"].append(name)
            continue
        plan["to_add"].append((name, repo, current))
    return plan


# --- main ----------------------------------------------------------------------------------

def read_token(from_stdin):
    if from_stdin:
        token = sys.stdin.readline().strip()
    elif sys.stdin.isatty():
        token = getpass.getpass("GitHub token (classic, 'user' scope; input hidden): ").strip()
    else:
        raise SystemExit("No terminal for a hidden prompt; pipe the token and pass --token-stdin.")
    if not token:
        raise SystemExit("No token given.")
    return token


def load_lists(gql, apply):
    """Read the token owner's lists and log who is signed in and with which scopes."""
    login, lists = get_lists(gql)
    scopes = ", ".join(gql.scopes) if gql.scopes is not None else "not reported (not a classic token?)"
    logger.info(f"signed in as {login}; {len(lists)} lists; token scopes: {scopes}")
    if apply and gql.scopes is not None and "user" not in gql.scopes:
        logger.warning("token has no 'user' scope; list changes will probably be refused")
    return lists


def find_list(lists, name):
    return {lst["name"].casefold(): lst for lst in lists}.get(name.casefold())


def require_list(lists, name):
    lst = find_list(lists, name)
    if lst is None:
        raise SystemExit(f"No list named {name!r}. Lists: {', '.join(sorted(l['name'] for l in lists))}")
    return lst


def apply_updates(gql, updates, list_names):
    """Send updateUserListsForItem for each (label, repo_id, wanted_list_ids). Return failures.

    Stops at once if the first update fails, since that usually means the token can't
    change lists at all.
    """
    failures = 0
    for i, (label, repo_id, wanted) in enumerate(updates, 1):
        try:
            result = set_item_lists(gql, repo_id, wanted)
        except GraphQLError as e:
            failures += 1
            logger.error(f"{label}: {e}")
            if i == 1:
                raise SystemExit("The first change failed, so stopping. If the error is about "
                                 "permissions, the token probably needs the classic 'user' scope.")
            continue
        if result != wanted:
            failures += 1
            logger.error(f"{label}: lists after update differ from what was sent "
                         f"(missing {sorted(list_names.get(x, x) for x in wanted - result)})")
        if i % 10 == 0 or i == len(updates):
            logger.info(f"updated {i}/{len(updates)}")
        gql.sleep(MUTATION_DELAY)
    return failures


def keeps(current, list_names):
    return ", ".join(sorted(list_names[i] for i in current)) or "no other lists"


def dry_run_done():
    print("\nDry run: nothing changed. Re-run with --apply to make these changes.")
    return 0


def cmd_add(args, gql):
    names = read_repos_file(args.repos_file)
    logger.info(f"{len(names)} repos in {args.repos_file}")
    lists = load_lists(gql, args.apply)

    target = find_list(lists, args.list)
    if target is None and not args.create:
        raise SystemExit(f"No list named {args.list!r}. Pass --create to create it.")
    at_cap = target is None and len(lists) >= MAX_LISTS
    if at_cap and args.apply:
        raise SystemExit(f"You have {len(lists)} lists, GitHub's reported limit of {MAX_LISTS}. "
                         "Merge or delete one before creating another.")

    members, _ = get_memberships(gql, lists)
    resolved = lookup_repos(gql, names)
    plan = plan_additions(names, resolved, members, target["id"] if target else None)
    list_names = {lst["id"]: lst["name"] for lst in lists}

    print(f"\nTarget list: {args.list}" + ("" if target else "  (will be created)"))
    print(f"  to add: {len(plan['to_add'])}, already in it: {len(plan['already'])}, "
          f"not found: {len(plan['missing'])}, not starred (skipped): {len(plan['unstarred'])}")
    for name, repo, current in plan["to_add"]:
        shown = repo["nameWithOwner"] + (f" (listed as {name})" if repo["nameWithOwner"] != name else "")
        print(f"  + {shown}  [keeps: {keeps(current, list_names)}]")
    for key, label in (("missing", "not found"), ("unstarred", "not starred, skipped")):
        for name in plan[key]:
            print(f"  ! {name}: {label}")
    if at_cap:
        print(f"\nWARNING: you have {len(lists)} lists, GitHub's reported limit of {MAX_LISTS}. "
              "--apply will refuse until a list is merged or deleted.")

    if not args.apply:
        return dry_run_done()
    if not plan["to_add"]:
        print("\nNothing to do.")
        return 0

    if target is None:
        target = create_list(gql, args.list, args.description)
        logger.info(f"created list {target['name']!r}")
        list_names[target["id"]] = target["name"]

    updates = [(name, repo["id"], current | {target["id"]}) for name, repo, current in plan["to_add"]]
    failures = apply_updates(gql, updates, list_names)
    print(f"\nDone: {len(updates) - failures} added, {failures} failed.")
    return 1 if failures else 0


def cmd_merge(args, gql):
    lists = load_lists(gql, args.apply)
    source, target = require_list(lists, args.source), require_list(lists, args.into)
    if source["id"] == target["id"]:
        raise SystemExit("--from and --into are the same list.")

    members, repo_names = get_memberships(gql, lists)
    list_names = {lst["id"]: lst["name"] for lst in lists}
    in_source = sorted((rid for rid, ids in members.items() if source["id"] in ids),
                       key=lambda rid: repo_names[rid].casefold())
    updates, already = [], []
    for rid in in_source:
        current = members[rid]
        if target["id"] in current:
            already.append(rid)
        else:
            updates.append((repo_names[rid], rid, current | {target["id"]}))

    print(f"\nMerge {source['name']!r} ({len(in_source)} repos) into {target['name']!r}, "
          f"then {'keep' if args.keep_source else 'delete'} {source['name']!r}")
    print(f"  to add: {len(updates)}, already in {target['name']!r}: {len(already)}")
    for label, rid, _ in updates:
        print(f"  + {label}  [keeps: {keeps(members[rid] - {source['id']}, list_names)}]")
    for rid in already:
        print(f"  = {repo_names[rid]}")

    if not args.apply:
        return dry_run_done()

    failures = apply_updates(gql, updates, list_names)
    if failures:
        print(f"\n{failures} repos could not be added to {target['name']!r}; "
              f"{source['name']!r} was NOT deleted. Fix and re-run.")
        return 1
    if not args.keep_source:
        delete_list(gql, source["id"])
        logger.info(f"deleted list {source['name']!r}")
    print(f"\nDone: {len(updates)} added to {target['name']!r}"
          + ("" if args.keep_source else f", {source['name']!r} deleted") + ".")
    return 0


def cmd_rename(args, gql):
    lists = load_lists(gql, args.apply)
    lst = require_list(lists, args.list)
    new = args.to.strip()
    if not new:
        raise SystemExit("--to is empty.")
    if "|" in new:
        raise SystemExit("List names can't contain '|': the dashboard splits selected lists on it.")
    clash = find_list(lists, new)
    if clash is not None and clash["id"] != lst["id"]:
        raise SystemExit(f"A list named {clash['name']!r} already exists. Use merge instead.")

    print(f"\nRename {lst['name']!r} ({lst['count']} repos) to {new!r}; description kept: "
          f"{lst['description']!r}")
    if not args.apply:
        return dry_run_done()
    renamed = rename_list(gql, lst["id"], new, lst["description"])
    print(f"\nDone: list is now {renamed['name']!r}.")
    return 0


COMMANDS = {"add": cmd_add, "merge": cmd_merge, "rename": cmd_rename}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    common.add_argument("--token-stdin", action="store_true", help="read the token from stdin")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", parents=[common], help="add repos from a file to a star list")
    add.add_argument("--list", required=True, help="star list name (matched ignoring case)")
    add.add_argument("--repos-file", required=True, help="file with one owner/repo per line")
    add.add_argument("--create", action="store_true", help="create the list if it doesn't exist")
    add.add_argument("--description", default=None, help="description for a newly created list")

    merge = sub.add_parser("merge", parents=[common],
                           help="add one list's repos to another, then delete the first")
    merge.add_argument("--from", dest="source", required=True, help="list to merge and delete")
    merge.add_argument("--into", required=True, help="list that receives the repos")
    merge.add_argument("--keep-source", action="store_true", help="don't delete the --from list")

    rename = sub.add_parser("rename", parents=[common], help="rename a star list")
    rename.add_argument("--list", required=True, help="current name (matched ignoring case)")
    rename.add_argument("--to", required=True, help="new name")

    args = parser.parse_args(argv)

    logger.remove()
    logger.add(sys.stderr, format="{time:HH:mm:ss} {level} {message}", level="INFO")

    gql = GitHubGraphQL(read_token(args.token_stdin))
    try:
        return COMMANDS[args.command](args, gql)
    except GraphQLError as e:
        logger.error(str(e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
