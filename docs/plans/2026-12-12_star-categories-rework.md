# Star categories rework: investigation notes (2026-12-12)

Planning notes only. Nothing here changes star lists on GitHub or code on `master`.
Data snapshot: `github_stars.json` at commit `8de0aa1` (7,955 repo entries).

## 1. How categories work today

- **Source of truth is GitHub star lists.** `scripts/update_star_lists.py` scrapes the
  HTML of `github.com/<user>?tab=stars` for list names, then each list's pages
  (`/stars/<user>/lists/<slug>?page=N`, 30 repos a page). There is no API call for lists.
- **Storage:** each repo in `github_stars.json` has a `lists: [...]` array of list *names*
  (not slugs or ids). `scripts/scrape_stars.py` creates new repos with `lists: []` and
  never touches lists on existing repos (`process_repo_batch`, which would reset them, is
  unused). `update_star_lists.py` only ever **appends** a name.
- **Publishing:** `scripts/slim_stars.jq` copies `lists` through unchanged to the Pages build.
- **Dashboard (`index.html`):** builds every list chip, color, treemap tile and stacked-area
  series from whatever names are in the data. No list name is hardcoded anywhere.
  The URL keeps selected lists as `?lists=A|B` and advanced conditions in `?c=[...]`.
- **Workflows:** `sync-stars.yml` runs scrape → update lists → READMEs → deploy daily.

### List counts (repos tagged in the JSON)

| Repos | List | | Repos | List |
|---:|---|---|---:|---|
| 9 | Serverless | | 236 | Windows |
| 19 | QUIC | | 266 | Apple and M1 virtualization |
| 19 | Sigstore | | 278 | PKI |
| 24 | Fuzzing | | 310 | Rust |
| 29 | eBPF | | 368 | Docker and OCI containers |
| 46 | Authentication | | 540 | Linux CLI Tools |
| 60 | JSON | | 611 | JavaScript |
| 72 | FFmpeg | | 758 | GoLang |
| 87 | API | | 837 | Infosec |
| 97 | WASM | | 981 | Python |
| 102 | SBOM and Reproducible Builds | | 1039 | DIY |
| 127 | K8S - Kubernetes | | 1277 | Devops |
| 144 | Bash | | 1295 | Machine Learning |
| 145 | Terraform | | 2286 | Music and Video |
| 172 | Networking | | | |
| 187 | AWS | | | |
| 192 | Github Actions | | | |
| 212 | CI/CD | | | |

32 lists in use. 619 repos have no list. Counts run a little high for the big lists
because tags are never removed (issue #32).

**The cap is 32 lists**, so every slot is taken. GitHub's own docs
(docs.github.com, "Saving repositories with stars") don't state a number; 32 comes from
the community-maintained `dead-claudia/github-limits` list, which says it was verified by
creating 32 lists and cites community discussion #8633.

### Thin lists and where their repos already overlap

| List | Repos | Most-shared other lists | Only in this list |
|---|---:|---|---:|
| Serverless | 9 | Devops 5, AWS 3 | 1 |
| QUIC | 19 | Networking 5, GoLang 4, PKI 4 | 6 |
| Sigstore | 19 | SBOM and Reproducible Builds 13, Devops 12 | 0 |
| Fuzzing | 24 | Infosec 8 | 8 |
| eBPF | 29 | Devops 16, Networking 5 | 10 |
| Authentication | 46 | Devops 23, Infosec 21, PKI 19 | 4 |
| JSON | 60 | GoLang 16, Linux CLI Tools 15 | 12 |

Natural merges: Sigstore → SBOM and Reproducible Builds (all 19 already overlap, maybe
rename it "Supply chain"); QUIC → Networking; Serverless → AWS or Devops; Fuzzing → Infosec;
Authentication → PKI (as "Identity and PKI"). That frees about 5 slots.

## 2. What a rename (or merge/delete) touches

No code change is needed for a rename. The problems are in the data and in saved links:

1. **Old name sticks.** After renaming a list on GitHub, the next run adds the new name but
   leaves the old one on every repo (append-only, #32). Both show on the dashboard. Fix
   with a one-time `jq` rewrite of `lists` in `github_stars.json`, committed right after the
   rename, or fix #32 first.
2. **Merges and deletes:** same issue. Repos keep the deleted list's tag in the JSON even
   though GitHub dropped it. A repo whose only list is deleted shows as listed locally but
   Unlisted on GitHub.
3. **Saved dashboard links** with `?lists=Old name` or a `c=` condition on the old name
   silently show nothing. Only matters if you've bookmarked or shared filtered views.
4. **GitHub list URLs** (`/stars/AriESQ/lists/<slug>`) change with the name. The scraper
   rediscovers them each run, so only outside links break.
5. **Colors** are assigned by list size rank, so they shift after merges. Cosmetic.
6. **Avoid `|` in names**, since the dashboard URL splits selected lists on it.

Files involved: `github_stars.json` (data rewrite), `scripts/update_star_lists.py` (the
append-only behavior), and nothing else. `index.html`, `slim_stars.jq`, workflows, tests
and `readmes/` don't reference list names.

## 3. Auto-categorizing by language

`metadata.language` (GitHub's primary language) is already in the data for every repo.
Compared to the existing language lists:

| Language | Repos with it | Already in list | Would be added | In list but other language |
|---|---:|---:|---:|---:|
| Python | 1629 | 852 (Python) | 777 | 129 |
| Go | 990 | 706 (GoLang) | 284 | 52 |
| Rust | 463 | 279 (Rust) | 184 | 31 |
| Shell | 433 | 117 (Bash) | 316 | 27 |
| JavaScript | 416 | 207 (JavaScript) | 209 | 404 |

622 repos have no language. Big gaps also exist for C++ (780), C (740), TypeScript (518).

Two ways to do it:

- **A. Virtual categories in the dashboard (recommended).** The dashboard already filters by
  language. Treat language as its own facet (or synthesize `lang:Python` tags in
  `slim_stars.jq` or the page) and drop the Python, GoLang, Rust, JavaScript and Bash
  GitHub lists. That frees 5 more slots with no API writes and no cap. Hand-curated
  exceptions (a Python tool written in C) are lost unless kept as their own list.
- **B. Write real GitHub lists.** GitHub's GraphQL API has `createUserList`,
  `updateUserListsForItem` and related mutations. A script would read each repo's current
  lists, add the language list, and write the full set back. Needs a token allowed to change
  your lists, keeps you at the cap, and growing Python past 1,200 repos adds another slow
  page-41 wait to each run (#34). Confirm whether `updateUserListsForItem` replaces the
  whole set before using it.

Reading lists through GraphQL instead of HTML would also fix #33 and #34 (items come back
with stable ids, no page-41 limit). Worth checking as part of either path.

## 4. Open issues about orphaned repos

- **#31** Unstarred repos are never removed from the JSON (about 245 stale entries in
  November; the count is 7,955 now).
- **#32** List tags are append-only, never removed. This is what makes renames, merges and
  deletes leave stale tags.
- **#33** Renamed or transferred repos lose their tags, because the JSON is keyed by the
  old `owner/name`. Proposed fix: key by `metadata.id`.
- **#34** Every run loses about 6 minutes to a `429` on page 41 of large lists.

Suggested order: fix #32 (with its "only replace when every list scraped completely" guard)
before renaming or merging anything, then #33 and #31. Otherwise each list change leaves
residue that needs manual cleanup.

## 5. A Virtualization list (added 2026-12-13)

"Apple and M1 virtualization" (266 repos) is mostly general macOS tools; only about 40 of
its repos are about VMs. Across all stars, 93 repos look like clear virtualization fits and
20 more are borderline (see `2026-12-13_virtualization-list-candidates.md`). 37 of the 93
are already in the Apple list; the other 56 are spread across Devops, Docker and OCI
containers, Windows, DIY and others, or have no list.

Suggested shape:

1. Free one slot, for example by merging Serverless (9 repos) into AWS.
2. Rename "Apple and M1 virtualization" to "macOS", since that's what it holds.
3. Create "Virtualization" and add the reviewed candidates. Mac VM tools can sit in both.

Steps 2 and 3 hit the append-only tag problem (#32): after the rename, every repo keeps the
old name in `github_stars.json` until it's rewritten once by hand or #32 is fixed.

## 6. Managing stars and lists through the API (added 2026-12-13)

Checked against GitHub's docs and GraphQL schema (local mirror, snapshot 2026-12-12) on
2026-12-13; tracked in #36. "Docs" means stated by GitHub; "community" means only reported
by third parties.

- **Stars (star or unstar a repo):** REST `PUT`/`DELETE /user/starred/{owner}/{repo}`, or
  GraphQL `addStar`/`removeStar` (takes the repo's node ID), so one GraphQL client can do
  both stars and lists.
  - Fine-grained token: the "Starring" user permission, write (docs). No extra permission
    is listed; Metadata (read) is included in every fine-grained token anyway.
  - Classic token: `public_repo` is "also required for starring public repositories"
    (docs). `repo` includes it, so the existing `gh` token (`gist`, `read:org`, `repo`)
    can already star and unstar.
- **Star lists:** no REST API. GraphQL has `createUserList`, `updateUserList`,
  `deleteUserList` and `updateUserListsForItem` (docs; the schema gives no scope notes).
  Lists are in public preview and "subject to change" (docs).
  - `updateUserListsForItem` **replaces** a repo's list membership: `listIds` is "The lists
    to which this item should belong" (docs). A script must send the repo's existing lists
    plus the new one.
  - Token: a **classic** token with the `user` scope; fine-grained tokens are rejected
    (community: discussion #8293, July 2026, and the github-star-organizer project). Not yet
    tested here. The existing `gh` token has no `user` scope, so it can't write lists.
- **Reading lists** (`user(login:) { lists }`): the docs describe lists as public, but the
  schema has `isPrivate`, so private lists probably exist and are visible only to their
  owner. Public lists should be readable with any token. That could replace the HTML
  scraping in `update_star_lists.py` and help with #33 and #34.
  - **Tested 2026-12-13 with the local `gh` token (`gist`, `read:org`, `repo`, no
    `user`):** works. It returned all 32 lists with item counts; none are private. Still
    untested with the Actions token.
  - The item counts are lower than the tags in `github_stars.json` for 27 of 32 lists (for
    example Music and Video: API 2207, JSON 2288). The JSON keeps tags for repos no longer in
    a list or no longer starred (#31, #39).
- **The account is at 32 lists, GitHub's reported cap** (community; the docs don't state a
  limit). Creating the Virtualization list (section 5) only works after a merge or delete
  frees a slot, so do the merges first.
- **This repo's workflows only use `secrets.GITHUB_TOKEN`**, the automatic Actions token.
  It is scoped to this repository and can't change your stars or lists. Any write needs a
  new token: run a script locally with a classic `user`-scope token, or store one as a
  separate Actions secret. The `user` scope also covers your profile, follows and email
  settings, so a local, short-lived token is the narrower choice.
