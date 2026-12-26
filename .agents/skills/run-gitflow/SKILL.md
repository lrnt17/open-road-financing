---
name: run-gitflow
description: Resume OpenRoad PR cleanup and prepare named work for manual GitHub merge. Use for Gitflow tasks, PR follow-up or a standalone cleanup check. Exclude walkthroughs and deployments.
---

# Run Gitflow

**The user alone merges every PR on GitHub.** Never merge a PR via UI, CLI or API, enable auto-merge, enqueue it or bypass protections. Confirmation in chat leaves this gate in place.

1. **Resume on every invocation.** Read AGENTS.md, docs/github.md and the PR template. Inspect status, remotes and worktrees. From the original checkout run the helper below before new work, even when given a task or PR number. Report results. For a bare invocation or cleanup-only request, stop here.
2. **Handle pending work.** Keep open and closed-unmerged branches. Recheck changed revisions before handoff. For an ambiguous match or unavailable GitHub evidence, preserve work, explain the blocker and retry next time. Continue independent work only when safely isolated, using a clean worktree from the updated remote base if necessary. Never auto-stash or force-delete.
3. **Prepare.** Resume the matching task or PR at its first unfinished step. Fetch and fast-forward the starting branch. Follow the guide for branch names and targets. Update completed WBS tasks and recount phase totals on the task branch only. Run applicable checks, stage intended paths, run `git diff --cached --check` and inspect `git diff --cached` for scope, secrets and borrower data.
4. **Publish.** Commit and push. Create or update one PR using the template. Check remote state before retrying uncertain writes. Verify target, full diff, head SHA, CI, resolved threads and required independent review. If behind, merge the base into the task branch, retest and push. Stop on failure. Recheck whenever the head or base changes.
5. **Hand off and exit immediately.** Record the tested PR with `--remember`. Give its link, source → target, tested SHA, checks and outstanding reviews. When ready, ask the user to click **Create a merge commit** on GitHub. Report recording failures. Never wait for the manual merge or poll after handoff.

## Cleanup helper

Use the absolute skill path when the checkout predates this version. Run with Python 3.12+ from the repository root.

```powershell
python .agents/skills/run-gitflow/scripts/finish.py --resume
python .agents/skills/run-gitflow/scripts/finish.py --resume --pr 11
python .agents/skills/run-gitflow/scripts/finish.py <branch> <base> <tested-sha> --remember <number>
```

The optional PR runs first. Check all pending handoffs and matching local branches. If public reads fail, verify through the authenticated GitHub connector. Require the same repo, source, intended target, exact tested head, confirmed merge and successful required checks on the head and merge SHA. Missing branches never prove a merge. Leave remote deletion to GitHub.

For a verified fallback use `<branch> <base> <tested-sha> --pr <number> --merged <verified-merge-sha>`. Follow section 4 of docs/github.md before release or hotfix cleanup: verify the tag on the exact commit, sync through manually merged PRs and include hotfixes in open releases. Preserve long-lived branches. Report PR, merge SHA, CI, any tag, branch state and pending steps.
