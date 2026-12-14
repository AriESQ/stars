import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from update_star_lists import apply_list_memberships


def make_repos():
    return {
        "a/one": {"lists": ["Old name", "Devops"]},
        "b/two": {"lists": ["Devops"]},
        "c/three": {"lists": []},
        "d/four": {},
    }


def test_complete_scrape_replaces_tags():
    repos = make_repos()
    memberships = {
        "a/one": ["Devops", "New name"],
        "c/three": ["Networking"],
    }
    changed = apply_list_memberships(repos, memberships, complete=True)
    assert repos["a/one"]["lists"] == ["Devops", "New name"]
    assert repos["b/two"]["lists"] == []
    assert repos["c/three"]["lists"] == ["Networking"]
    assert "lists" not in repos["d/four"]  # unchanged: no tags before or after
    assert changed == 3


def test_incomplete_scrape_only_appends():
    repos = make_repos()
    memberships = {"a/one": ["Devops", "New name"], "d/four": ["DIY"]}
    changed = apply_list_memberships(repos, memberships, complete=False)
    assert repos["a/one"]["lists"] == ["Old name", "Devops", "New name"]
    assert repos["b/two"]["lists"] == ["Devops"]
    assert repos["d/four"]["lists"] == ["DIY"]
    assert changed == 2


def test_no_change_keeps_order():
    repos = {"a/one": {"lists": ["B", "A"]}}
    changed = apply_list_memberships(repos, {"a/one": ["A", "B"]}, complete=True)
    assert repos["a/one"]["lists"] == ["B", "A"]
    assert changed == 0


def test_unknown_repo_is_ignored():
    repos = {"a/one": {"lists": []}}
    changed = apply_list_memberships(repos, {"x/missing": ["A"]}, complete=True)
    assert repos == {"a/one": {"lists": []}}
    assert changed == 0
