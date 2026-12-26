---
name: project-checkin
description: Reconcile OpenRoad's WBS and user stories against project evidence, identify blockers and recommend the next task. Use for progress check-ins, backlog audits and tracking updates.
---

# Project check-in

1. Read `AGENTS.md`, `docs/work-breakdown-structure.md` and `docs/user-stories.md`. From the root run `python .agents/skills/project-checkin/scripts/audit.py`. Inspect local changes and compare with available `develop` history and merged PRs. Label drafts, local work and stale or unavailable evidence.
2. Investigate discrepancies and pending work. Check task deliverables and each story criterion against linked tasks across **all phases**, tests, reviewed documents and explicit user confirmations. Allow standalone tasks. Flag unmapped stories, missing coverage and unresolved decisions. Dates are estimates. Never infer completion from a file's existence or a task count.
3. Apply supported updates on check-in unless the user requests a read-only audit. Edit only the two trackers. Preserve user edits and flag disputed statuses for review. Use WBS statuses for both. Mark tasks Done once verified, then recount unique tasks per phase from the rows. For stories, append Status and Evidence columns if absent. Link each verified criterion to a test, document or merged PR. Use Done only with full coverage, Blocked for a confirmed impediment, In progress for partial work and Not started for untouched work. For new columns leave uncertain statuses blank and record the missing evidence. Keep scope, dates, priorities and business decisions intact.
4. Rerun the audit after edits, preview Markdown and verify links. Report phase counts, story gaps, blockers and one next WBS ID with its rationale. Prefer ready prerequisites and Must stories in the current phase. Leave implementation and Git writes to a separate request for `$run-gitflow`.
