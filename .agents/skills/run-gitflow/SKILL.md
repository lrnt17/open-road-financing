---
name: run-gitflow
description: Execute OpenRoad Financing's end-to-end Gitflow routine for a specified WBS task, prepared change, release or hotfix. Use when asked to take work through GitHub merge and cleanup. Exclude Git questions, walkthroughs and deployments.
---

# Run Gitflow

Take over immediately. Run the authorized workflow through completion without asking the user to perform routine steps. Stay within the named task. If the change is unclear, ask before writing.

1. **Locate the work.** Read `AGENTS.md`, `docs/github.md` and the PR template. Inspect status, staged and unstaged changes, remotes, branch history and existing PRs. Resume the matching branch or PR at its first unfinished step. Preserve unrelated work. Stop if changes cannot be safely isolated.
2. **Branch.** Fetch origin and fast-forward the starting branch. Use the guide's naming and targets: features and bugfixes go from and into `develop`, releases from `develop` into `main`, hotfixes from `main` into `main`. Verify the actual PR base even when GitHub suggests a default.
3. **Prepare the change.** Apply only the requested edits or use the prepared files. For completed WBS work, update the task and reconcile the phase Done count once. Run applicable project checks. Stage only intended paths, run `git diff --cached --check` and inspect `git diff --cached` for scope, secrets and borrower data. Follow the guide's commit and PR naming.
4. **Publish and verify.** Push the task branch and create or update one PR using the template. Record actual checks and results. Review the full PR diff. If the base advances, merge it into the task branch, recheck and push. Wait for required CI on the latest revision and independent review where required. Stop on failed checks and report the failure. Never bypass protections.
5. **Merge and sync.** Verify the target and tested head SHA immediately before creating a merge commit. For releases and hotfixes, follow section 4 of `docs/github.md`: verify merged CI, tag the exact tested commit once, sync back through PRs and include hotfixes in open releases. Apply the same review gates to each PR.
6. **Finish.** Fast-forward local `develop`, verify integration and remove only merged task branches locally and remotely. Check `git status -sb`. Report PR links, checks, merge SHA, any tag and local state.

After an ambiguous remote response, verify GitHub state before retrying. If blocked, preserve progress and report the exact blocker and remaining step.
