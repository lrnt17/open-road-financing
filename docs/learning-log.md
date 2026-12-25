# OpenRoad Financing learning log

Keep one entry per [roadmap phase](../README.md#roadmap). Update it as you work.
Record what you tried, what you observed and how to reproduce the result.
Link to tests, pull requests or [decision records](adr/) for evidence.

## P0 — Foundations (in progress)

### What happened

After [PR #1](https://github.com/lrnt17/open-road-financing/pull/1) merged into
`develop`, GitHub still offered to compare branches. The pull request was closed.
The setup guide and WBS had reached `develop` while `main` still held the initial
commit.

### How to check

After a feature merge, run these commands from the project root.

```powershell
git fetch origin
git log --oneline origin/main..origin/develop
git diff --stat origin/main...origin/develop
```

The log lists commits on `develop` that `main` lacks. The diff shows the files
changed on `develop` since the branches last shared a commit. Check the PR's base
and merge status before opening another PR. Follow the [release steps](github.md)
when the work is ready for `main`.

### Phase review

At [WBS 0.3.6](work-breakdown-structure.md), explain a repayment schedule aloud.
Use a synthetic loan to show how flat and declining-balance interest differ.
Link the tests that verify the totals to the cent and record any open questions.
