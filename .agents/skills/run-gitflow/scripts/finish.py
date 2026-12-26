"""Remember a tested handoff and reconcile local branches on the next Gitflow run."""

import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

REPO = "lrnt17/open-road-financing"
TARGETS = {"feature": "develop", "bugfix": "develop", "release": "main", "hotfix": "main"}


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def github(route):
    with urlopen(f"https://api.github.com/repos/{REPO}/{route}", timeout=15) as response:
        return json.load(response)


def validate(branch, base, tested):
    require("/" in branch and TARGETS.get(branch.split("/")[0]) == base, "unexpected branch or base")
    git("check-ref-format", "--branch", branch)
    require(re.fullmatch("[0-9a-f]{40}", tested), "expected full tested SHA")


def remember(folder, number, branch, base, tested, reason):
    validate(branch, base, tested)
    record = dict(repo=REPO, number=number, branch=branch, base=base, tested=tested, reason=reason)
    path = folder / f"{number}.json"
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(record, indent=2), encoding="utf-8")
    temp.replace(path)


def verified(pr, number, branch, base, tested):
    require(pr["number"] == number and pr["base"]["repo"]["full_name"] == REPO,
            "unexpected repository or PR")
    require(pr["base"]["ref"] == base and pr["head"]["ref"] == branch, "PR branches changed")
    require(pr["head"]["repo"]["full_name"] == REPO, "unexpected source repository")
    require(pr["head"]["sha"] == tested, "head changed; repeat checks and review")
    if not (pr["merged"] and pr["merged_at"]):
        return None, "still open" if pr["state"] == "open" else "closed without merging"

    # Verify the exact source and integration commits, including manually opened PRs.
    for sha in (tested, pr["merge_commit_sha"]):
        require(re.fullmatch("[0-9a-f]{40}", sha), "invalid commit ID")
        checks = github(f"commits/{sha}/check-runs?check_name=Repository%20checks&filter=latest")
        runs = [run for run in checks["check_runs"] if run["name"] == "Repository checks"
                and run["app"]["slug"] == "github-actions" and run["head_sha"] == sha]
        require(runs and all(run["conclusion"] == "success" for run in runs),
                f"verify required CI on {sha}")
    return pr["merge_commit_sha"], "merged"


def finish(branch, base, tested, merged):
    validate(branch, base, tested)
    require(re.fullmatch("[0-9a-f]{40}", merged), "expected full merge SHA")
    git("fetch", "--prune", "origin")
    git("merge-base", "--is-ancestor", merged, f"origin/{base}")
    parents = git("show", "-s", "--format=%P", merged).split()
    require(len(parents) == 2 and parents[1] == tested, "merge differs from tested head")
    local = f"refs/heads/{branch}"
    if git("branch", "--list", branch):
        require(git("rev-parse", local) == tested, "local branch has different commits")
    require(not git("ls-remote", "--heads", "origin", local), "remote branch still exists")
    require(not git("status", "--porcelain"), "working tree has local changes")
    current = git("branch", "--show-current")
    require(current in (branch, "develop"), "another branch is checked out")
    if current == branch:
        git("switch", "develop")
    git("merge", "--ff-only", "--no-autostash", "origin/develop")
    require(git("rev-parse", "HEAD") == git("rev-parse", "origin/develop"), "develop is ahead")
    if not git("branch", "--list", branch):
        return "develop synchronized; task branch already absent"
    require(f"branch {local}" not in git("worktree", "list", "--porcelain").splitlines(),
            "branch is checked out in another worktree")
    git("merge-base", "--is-ancestor", merged, "develop")
    require(git("rev-parse", local) == tested, "local branch moved during sync")
    return git("branch", "-d", branch)


def discover(branch):
    query = urlencode(dict(head=f"{REPO.split('/')[0]}:{branch}", state="all", per_page=2))
    matches = github(f"pulls?{query}")
    if not matches:
        return None
    require(len(matches) == 1, "multiple matching PRs; specify a PR number")
    return matches[0]["number"]


def resume(folder, first=None):
    pending = {}
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        require(data["repo"] == REPO and path.stem == str(data["number"]), "invalid record")
        pending[data["number"]] = (data["branch"], data["base"], data["tested"])

    checked = set()
    known = {item[0] for item in pending.values()}

    def process(number, expected=None):
        if number in checked:
            return
        checked.add(number)
        verified_identity = False
        try:
            pr = github(f"pulls/{number}")
            if expected is None:
                branch = pr["head"]["ref"]
                expected = branch, pr["base"]["ref"], pr["head"]["sha"]
            branch, base, tested = expected
            known.add(branch)
            validate(*expected)
            merged, reason = verified(pr, number, *expected)
            verified_identity = True
            if merged:
                print(f"#{number} merged {merged} into {base}")
                require(base == "develop", "verify release and sync before cleanup")
                reason = finish(*expected, merged)
        except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
            reason = str(exc)
            if number in pending or verified_identity:
                remember(folder, number, *expected, reason)
            print(f"#{number} pending: {reason}")
            return
        print(f"#{number} {branch}: {reason}")
        if merged or reason == "closed without merging":
            (folder / f"{number}.json").unlink(missing_ok=True)

    if first:
        process(first, pending.get(first))
    for number, expected in pending.items():
        process(number, expected)
    branches = git("for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines()
    for branch in branches:
        kind = branch.split("/")[0]
        if kind not in TARGETS or "/" not in branch or branch in known:
            continue
        try:
            number = discover(branch)
            if number:
                process(number, (branch, TARGETS[kind], git("rev-parse", f"refs/heads/{branch}")))
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            print(f"{branch} pending: {exc}")
    if not checked:
        print("No matching PRs checked. Skipped branches are retried next time.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="*", metavar="BRANCH BASE TESTED_SHA")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--resume", action="store_true")
    mode.add_argument("--remember", type=int)
    mode.add_argument("--merged", help="Exact merge SHA independently verified on GitHub")
    parser.add_argument("--pr", type=int, help="Check this PR first, once")
    args = parser.parse_args()
    require(re.fullmatch(r"(?:https://github\.com/|git@github\.com:)" + re.escape(REPO)
                         + r"(?:\.git)?", git("remote", "get-url", "origin")), "unexpected origin")
    folder = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / "run-gitflow"
    folder.mkdir(exist_ok=True)
    if args.resume or (args.pr and not args.task and not args.remember and not args.merged):
        if args.task:
            parser.error("--resume takes only an optional --pr NUMBER")
        resume(folder, args.pr)
        return
    if len(args.task) != 3 or not (args.pr or args.remember or args.merged):
        parser.error("use --resume, or supply branch, base, tested SHA and proof")
    if args.remember:
        remember(folder, args.remember, *args.task, "awaiting manual merge")
        print(f"Saved PR #{args.remember} for next invocation")
    elif args.merged:
        print(finish(*args.task, args.merged))
        if args.pr:
            (folder / f"{args.pr}.json").unlink(missing_ok=True)
    else:
        validate(*args.task)
        merged, reason = verified(github(f"pulls/{args.pr}"), args.pr, *args.task)
        if merged and args.task[1] == "develop":
            print(finish(*args.task, merged))
        else:
            print(reason)


if __name__ == "__main__":
    main()
