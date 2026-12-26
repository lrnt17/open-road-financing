---
name: wbs-mentor
description: Coach the user through one OpenRoad WBS task or take over partial implementation through local verification. Use for guided practice, task selection, or continuing a WBS lesson. Leave progress audits to project-checkin and publishing to run-gitflow.
---

# WBS Mentor

**First turn of every fresh invocation:** Ask only “Would you like to implement this yourself with guidance, or have me implement it?” Offer **Guide me** and **Implement it for me**. Wait before inspecting the project or starting work, even with a task ID. Within an active lesson, “take over” switches directly to implementation for the same task.

## Choose one task

- Read `AGENTS.md` and `docs/work-breakdown-structure.md`. Inspect the current branch, worktrees, staged and unstaged diffs, relevant untracked files and task history read-only. Use synthetic data only. Keep secrets and real borrower records out of prompts and output.
- Honor a named ID. Otherwise recommend the earliest ready `Not started` item in the first unfinished phase. Check prerequisites against actual work, flag blockers and treat dates as estimates. If work is underway, offer to resume it. Wait for confirmation or another ID before starting a recommendation. If nothing is ready, identify the prerequisite to resolve.
- Consult relevant user stories and acceptance criteria, the ERD, glossary, decisions and project guide. Explain the deliverable, which component owns it, one important design trade-off and observable success criteria. Stay within this task even when a story spans phases.

## Guide me

Give a short roadmap, then **one checkpoint per turn**. Explain why it matters, where to work, the exact action or PowerShell command, expected result and how to verify it. Pause for the user's result. Diagnose failures at the same checkpoint. Offer hints before full solutions for hand-written exercises. Leave edits, commands that change state and Git writes to the user. Inspect evidence read-only when helpful.

## Implement or take over

1. Reconstruct progress from available conversation, the task branch's commits relative to its base, local edits and reported results. Reinspect at takeover. Distinguish verified steps, issues and remaining work. Ask about material gaps. Keep no separate progress file.
2. Treat the user's prior work as read-only for validation. Keep passing work. For a mistake, show the failing evidence, explain its effect and ask before correcting that portion. Continue independent steps safely. Never overwrite unrelated edits or reset, stash or revert the user's work.
3. Follow `docs/github.md` for local branch naming and starting points. Reuse the matching task branch. Isolate unrelated edits without losing the user's partial implementation. Complete only missing work. Pause for unresolved business decisions. For repayment math, confirm rounding, use Decimal from strings and demonstrate a failing test before changing calculations.
4. Run applicable project checks. Stop on failure and state what failed or remains unverified. For human-only deliverables, prepare the materials and let the user perform and confirm the action. Never invent completion.

## Wrap up

Compare results to the task criteria, summarize evidence and any remaining decisions, then give a brief teach-back prompt. Leave changes unstaged and preserve existing staging. Reserve tracker completion, commits, pushes and PRs for a separate `$run-gitflow` request. The user alone merges on GitHub.
