"""Sync develop and remove a verified task branch after a manual GitHub merge."""

import argparse
import json
import re
import subprocess
import time
from urllib.request import urlopen


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def require(condition, reason):
    if not condition:
        raise SystemExit(f"Cleanup skipped: {reason}")


def watch(number, branch, base, tested):
    """Read the public PR for up to ten minutes. Only a confirmed merge unlocks cleanup."""
    repo = "lrnt17/open-road-financing"
    url = f"https://api.github.com/repos/{repo}/pulls/{number}"
    deadline = time.monotonic() + 600
    while True:
        with urlopen(url, timeout=15) as response:
            pr = json.load(response)
        require(pr["base"]["ref"] == base and pr["head"]["ref"] == branch,
                "PR branches changed")
        require(pr["head"]["repo"]["full_name"] == repo, "unexpected source repository")
        require(pr["head"]["sha"] == tested, "head changed; repeat checks and review")
        if pr["merged"] and pr["merged_at"]:
            return pr["merge_commit_sha"]
        require(pr["state"] == "open", "closed without merging")
        remaining = deadline - time.monotonic()
        require(remaining > 0, "still open; resume with the PR number later")
        time.sleep(min(30, remaining))


def finish(branch, base, tested, merged):
    prefixes = {"develop": ("feature/", "bugfix/"), "main": ("release/", "hotfix/")}
    require(branch.startswith(prefixes[base]), "unexpected branch or target")
    git("check-ref-format", "--branch", branch)
    for sha in (tested, merged):
        require(re.fullmatch("[0-9a-f]{40}", sha), "supply full commit IDs")

    git("fetch", "--prune", "origin")
    git("merge-base", "--is-ancestor", merged, f"origin/{base}")
    parents = git("show", "-s", "--format=%P", merged).split()
    require(len(parents) == 2 and parents[1] == tested, "merge differs from tested head")
    require(not git("status", "--porcelain"), "working tree has local changes")
    current = git("branch", "--show-current")
    require(current in (branch, "develop"), "another branch is checked out")
    local = f"refs/heads/{branch}"
    if git("branch", "--list", branch):
        require(git("rev-parse", local) == tested, "local branch has different commits")
    if current == branch:
        git("switch", "develop")
    git("merge", "--ff-only", "origin/develop")
    require(git("rev-parse", "HEAD") == git("rev-parse", "origin/develop"), "develop is ahead")
    if not git("branch", "--list", branch):
        print("Task branch already absent locally")
        return
    require(not git("ls-remote", "--heads", "origin", local), "remote branch still exists")
    require(f"branch {local}" not in git("worktree", "list", "--porcelain").splitlines(),
            "branch is checked out in another worktree")
    git("merge-base", "--is-ancestor", merged, "develop")
    require(git("rev-parse", local) == tested, "local branch moved during sync")
    print(git("branch", "-d", branch))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("branch")
    parser.add_argument("base", choices=("develop", "main"))
    parser.add_argument("tested")
    proof = parser.add_mutually_exclusive_group(required=True)
    proof.add_argument("--pr", type=int, help="Watch a public GitHub PR by number")
    proof.add_argument("--merged", help="Merge SHA already verified through GitHub")
    args = parser.parse_args()
    merge_sha = args.merged or watch(args.pr, args.branch, args.base, args.tested)
    print("Confirmed merge:", merge_sha, flush=True)
    finish(args.branch, args.base, args.tested, merge_sha)
