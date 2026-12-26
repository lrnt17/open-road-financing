---
name: run-gitflow
description: Prepare OpenRoad WBS work, changes, releases or hotfixes for manual GitHub merge and resume safe cleanup after the user merges. Use for Gitflow execution and PR follow-up. Exclude walkthroughs and deployments.
---

# Run Gitflow

**The user alone merges every PR on GitHub.** Never merge a PR via UI, CLI or API, enable auto-merge, enqueue it or bypass protections. A request to proceed or confirmation in chat leaves this gate in place.

1. **Resume first.** Read AGENTS.md, docs/github.md and the PR template. Inspect local changes, worktrees, remotes, history and matching PRs (including closed ones). Resume the named work at its first unfinished step. Ask if scope is ambiguous. Preserve unrelated edits. For a merged PR go to step 5. For a closed unmerged PR stop and keep its branch.
2. **Prepare.** Fetch and fast-forward the starting branch. Follow the guide's naming and targets. Use develop for routine work and main for release and hotfix PRs. Isolate the requested work. Update completed WBS items and recount phase totals on the task branch only. Run applicable checks, stage intended paths, run `git diff --cached --check` and review `git diff --cached` for scope, secrets and borrower data.
3. **Publish.** Commit and push, then create or update one PR using the template. Verify base, full diff, current head SHA, required CI, resolved threads and any independent review. If behind, merge the base into the task branch, retest and push. Stop on failure. Verify remote state before retrying ambiguous writes.
4. **Hand off.** Give the PR link, source → target, tested SHA, checks and outstanding reviews. Once ready, ask the user to click **Create a merge commit** on GitHub. Run the helper below with `--pr` to watch every 30 seconds for up to 10 minutes while active. If public API reads fail, poll with the GitHub connector for the remaining time. Invalidate stale checks on head or base change and reverify before announcing readiness. On timeout report the PR and resume on the next invocation. Never treat a closed PR or missing branch as proof of merge.
5. **Finish after merge.** Confirm GitHub reports merged into the intended base with the verified head. Check merged CI and remote deletion. Follow section 4 of docs/github.md for releases and hotfixes, including exact-SHA tagging and sync PRs. Repeat the manual gate on every PR. The watcher cleans up verified short-lived branches from the original checkout. For release or hotfix PRs, poll separately and use `--merged` only after release verification and sync. Skip cleanup for long-lived source branches. Leave remote deletion to GitHub. Report the PR, merge SHA, CI, any tag, branch state and skipped steps.

```powershell
python .agents/skills/run-gitflow/scripts/finish.py <branch> <base> <tested-head-sha> --pr <number>
```

For a confirmed merge on resume, replace `--pr <number>` with `--merged <verified-merge-sha>`. Use the helper from the skill directory by absolute path if the checkout predates this skill. If cleanup is blocked, preserve the work and retry on the next invocation. Never force-delete or auto-stash.
