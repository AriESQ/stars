"""Add starred repos to a GitHub star list through the GraphQL API.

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

Example:

    uv run python scripts/star_lists.py add --list Virtualization --create \\
        --repos-file data/star-lists/virtualization.txt            # dry run
    uv run python scripts/star_lists.py add --list Virtualization --create \\
        --repos-file data/star-lists/virtualization.txt --apply    # write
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
      nodes { id name items { totalCount } }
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
        lists += [{"id": n["id"], "name": n["name"], "count": n["items"]["totalCount"]}
                  for n in page["nodes"]]
        if not page["pageInfo"]["hasNextPage"]:
            return login, lists
        after = page["pageInfo"]["endCursor"]


def get_memberships(gql, lists):
    """Map repo node id -> set of list ids, reading every list's items.

    Raises if the number of items read for a list differs from its totalCount, because a
    missed membership would be dropped by updateUserListsForItem.
    """
    members = {}
    for i, lst in enumerate(lists, 1):
        seen, after, total = 0, None, None
        while True:
            items = gql.query(LIST_ITEMS_QUERY, {"id": lst["id"], "after": after})["node"]["items"]
            total = items["totalCount"]
            for node in items["nodes"]:
                if node and node.get("id"):
                    members.setdefault(node["id"], set()).add(lst["id"])
                    seen += 1
            if not items["pageInfo"]["hasNextPage"]:
                break
            after = items["pageInfo"]["endCursor"]
        if seen != total:
            raise GraphQLError(f"list {lst['name']!r}: read {seen} of {total} items; refusing to "
                               "continue, since a missed membership would be removed")
        logger.info(f"read list {i}/{len(lists)}: {lst['name']} ({seen} repos)")
    return members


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


def cmd_add(args, gql):
    names = read_repos_file(args.repos_file)
    logger.info(f"{len(names)} repos in {args.repos_file}")

    login, lists = get_lists(gql)
    logger.info(f"signed in as {login}; {len(lists)} lists; token scopes: "
                f"{', '.join(gql.scopes) if gql.scopes is not None else 'not reported (not a classic token?)'}")
    if args.apply and gql.scopes is not None and "user" not in gql.scopes:
        logger.warning("token has no 'user' scope; list changes will probably be refused")

    by_name = {lst["name"].casefold(): lst for lst in lists}
    target = by_name.get(args.list.casefold())
    if target is None and not args.create:
        raise SystemExit(f"No list named {args.list!r}. Pass --create to create it.")
    if target is None and len(lists) >= MAX_LISTS:
        raise SystemExit(f"You have {len(lists)} lists, GitHub's reported limit of {MAX_LISTS}. "
                         "Merge or delete one before creating another.")

    members = get_memberships(gql, lists)
    resolved = lookup_repos(gql, names)
    plan = plan_additions(names, resolved, members, target["id"] if target else None)
    list_names = {lst["id"]: lst["name"] for lst in lists}

    print(f"\nTarget list: {args.list}" + ("" if target else "  (will be created)"))
    print(f"  to add: {len(plan['to_add'])}, already in it: {len(plan['already'])}, "
          f"not found: {len(plan['missing'])}, not starred (skipped): {len(plan['unstarred'])}")
    for name, repo, current in plan["to_add"]:
        keep = ", ".join(sorted(list_names[i] for i in current)) or "no other lists"
        shown = repo["nameWithOwner"] + (f" (listed as {name})" if repo["nameWithOwner"] != name else "")
        print(f"  + {shown}  [keeps: {keep}]")
    for key, label in (("missing", "not found"), ("unstarred", "not starred, skipped")):
        for name in plan[key]:
            print(f"  ! {name}: {label}")

    if not args.apply:
        print("\nDry run: nothing changed. Re-run with --apply to make these changes.")
        return 0
    if not plan["to_add"]:
        print("\nNothing to do.")
        return 0

    if target is None:
        target = create_list(gql, args.list, args.description)
        logger.info(f"created list {target['name']!r}")
        list_names[target["id"]] = target["name"]

    failures = 0
    for i, (name, repo, current) in enumerate(plan["to_add"], 1):
        wanted = current | {target["id"]}
        try:
            result = set_item_lists(gql, repo["id"], wanted)
        except GraphQLError as e:
            failures += 1
            logger.error(f"{name}: {e}")
            if i == 1:
                raise SystemExit("The first change failed, so stopping. If the error is about "
                                 "permissions, the token probably needs the classic 'user' scope.")
            continue
        if result != wanted:
            failures += 1
            logger.error(f"{name}: lists after update differ from what was sent "
                         f"(missing {sorted(list_names.get(x, x) for x in wanted - result)})")
        if i % 10 == 0 or i == len(plan["to_add"]):
            logger.info(f"updated {i}/{len(plan['to_add'])}")
        gql.sleep(MUTATION_DELAY)

    print(f"\nDone: {len(plan['to_add']) - failures} added, {failures} failed.")
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add repos from a file to a star list")
    add.add_argument("--list", required=True, help="star list name (matched ignoring case)")
    add.add_argument("--repos-file", required=True, help="file with one owner/repo per line")
    add.add_argument("--create", action="store_true", help="create the list if it doesn't exist")
    add.add_argument("--description", default=None, help="description for a newly created list")
    add.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    add.add_argument("--token-stdin", action="store_true", help="read the token from stdin")
    args = parser.parse_args(argv)

    logger.remove()
    logger.add(sys.stderr, format="{time:HH:mm:ss} {level} {message}", level="INFO")

    gql = GitHubGraphQL(read_token(args.token_stdin))
    try:
        return cmd_add(args, gql)
    except GraphQLError as e:
        logger.error(str(e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
