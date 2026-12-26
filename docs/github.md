# OpenRoad Financing · GitHub and Gitflow

One public repository on a personal GitHub Free account. `develop` is the default branch for integration. `main` holds releases. Use synthetic data only, including screenshots, issues and logs.

## 1. Repository setup (WBS 0.2.1)

[lrnt17/open-road-financing](https://github.com/lrnt17/open-road-financing) is public. Start in section 3 for daily work. On a new computer, run these commands once:

```powershell
git clone https://github.com/lrnt17/open-road-financing.git
cd open-road-financing
git switch develop
```

<details>
<summary>Initial setup and branch protection settings</summary>

1. Enable two-factor authentication. Use the GitHub-provided `noreply` address under **Settings → Emails** for commits if you want a private email. Check `git config user.name` and `git config user.email` before committing.
2. At [New repository](https://github.com/new), choose your personal account, **open-road-financing**, **Public**. Leave README, .gitignore and license blank. Decide on a license separately before granting reuse rights.
3. In **Settings → General**, enable merge commits and disable squash and rebase merges. Under **Pull Requests**, enable **Automatically delete head branches** and disable **Allow auto-merge**. Set `develop` as the default after both branches exist. Enable Issues and Actions. Under **Actions → General**, use read-only workflow permissions.
4. Open PowerShell in the folder containing this README. Prefer a working copy outside OneDrive for active Git work. Check the staged file list and contents before publishing.

```powershell
git init -b main
git remote add origin https://github.com/lrnt17/open-road-financing.git
git add .github .gitattributes .gitignore README.md docs api web infra
git status --short
git diff --cached --check
git diff --cached
git commit -m "chore(repo): initialize OpenRoad Financing (0.2.1)"
git push -u origin main
git switch -c develop
git push -u origin develop
```

Use the Git Credential Manager browser prompt for HTTPS. Confirm both branches point to the same commit and **Actions → CI → Repository checks** passes.

### Protect both branches

Under **Settings → Rules → Rulesets → New branch ruleset**, name it `gitflow`, set **Active**, and include the exact branch names `main` and `develop`. Leave the bypass list empty.

- Restrict deletions, block force pushes and require a pull request. Set required approvals to **0** for solo work. Require conversation resolution. Keep linear history off to allow merge commits.
- Require status checks, select **Repository checks** from GitHub Actions after its first run and require branches to be up to date. If missing, rerun CI and refresh the settings.
- Enable secret scanning and push protection under **Settings → Code security**. Keep credentials and borrower files outside the working tree.
- Verify that a PR to `develop` requires **Repository checks** before merging.

[GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository) · [GitHub Free Actions usage](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

</details>

## 2. Name the work

Use lowercase kebab-case for descriptions. Put the WBS ID in the branch and PR. Use the same title style for commits and PRs.

| Work | Start from | Branch example | PR target |
|---|---|---|---|
| Feature, docs or tooling | develop | `feature/0.2.2-agent-guidance` | develop |
| Routine fix | develop | `bugfix/0.3.4-rounding` | develop |
| Stabilize a release | develop | `release/0.1.0` | main, then sync main into develop |
| Urgent released bug | main | `hotfix/0.1.1` | main, then sync main into develop |

Use `type(scope): imperative summary (WBS ID)`, e.g. `docs(repo): document agent rules (0.2.2)`. Types include `feat`, `fix`, `test`, `docs`, `refactor`, `ci` and `chore`. Scopes include `api`, `web`, `infra` and `repo`. Link related issues in the PR.

## 3. Every task and push

Start with a clean working tree. Example for the next task:

```powershell
git switch develop
git pull --ff-only origin develop
git switch -c feature/0.2.2-agent-guidance
# Edit AGENTS.md, then run the applicable checks below.
git status --short
git add AGENTS.md
git diff --cached --check
git diff --cached
git commit -m "docs(repo): document agent rules (0.2.2)"
git push -u origin HEAD
```

**Before each commit**, stop on failures and review every staged file. Run checks from the indicated directory as each component comes online.

| When | Directory | Checks |
|---|---|---|
| Today | root | Check Markdown links and preview changed docs. Run the staged checks above. |
| Python with uv and test tools installed | api/ | `uv run ruff check .`, `uv run ruff format --check .`, `uv run pytest` |
| Dockerfile added | root | `docker build -t open-road-financing-api:local ./api` |
| Vite with npm lockfile and scripts added | web/ | `npm ci`, `npm run lint`, `npm run build` |

Open a PR on GitHub. **Change the base to develop** for features and routine fixes. Review **Files changed**, record test results and wait for green checks. Get a second person to review authentication, secrets handling or infrastructure before merging. The solo ruleset relies on you for this step. Write tests first for interest and schedule math.

For corrections, repeat the checks, stage, commit and run `git push`. If the base advances, fetch origin, merge the updated base into the task branch, retest and push.

### Manual merge and automatic cleanup

Only the repository owner clicks **Create a merge commit** on GitHub for each PR. Check the target, latest tested commit, CI and required reviews first. Treat any new revision as needing fresh checks. An instruction in chat never triggers a merge.

GitHub automatically deletes eligible PR source branches after merge. The deletion and force-push rules protect both long-lived branches. If a branch remains, check for other PRs or restrictions before cleanup.

`$run-gitflow` records the PR number, repository, branches and tested commit under Git's common directory so worktrees share the handoff. It gives you the PR link and exits immediately. Merge whenever you're ready.

Every invocation checks pending PRs and local feature, bugfix, release and hotfix branches before starting new work. Use `$run-gitflow` alone for a cleanup report. Use `$run-gitflow #11` to check a specific PR first. A PR number is optional.

After GitHub confirms the merge, the helper checks the target, tested revision and CI, fetches and prunes remote references, fast-forwards local `develop` and removes the merged local task branch with `git branch -d`. A closed, unmerged PR keeps its branch. Release and hotfix cleanup waits for tagging and synchronization.

Local changes, extra commits, another worktree or uncertain GitHub results can delay cleanup. The skill reports the reason and retries on the next run. Independent work can continue in a clean, separate worktree.

## 4. Release and hotfix

1. From updated `develop`, run `git switch -c release/0.1.0` and `git push -u origin HEAD`. Freeze features and test the candidate. For an emergency patch start from updated `main` using `hotfix/0.1.1`.
2. Manually merge the PR into `main` on GitHub. Copy the full merge commit SHA from the merged PR. Wait for CI on that exact SHA before tagging it, even if the source branch is gone. Use major.minor.patch for breaking changes, features and fixes. Never reuse a published tag.

```powershell
git fetch origin main
$mergeSha = Read-Host "Full SHA of the verified merge commit"
git tag -a v0.1.0 "$mergeSha" -m "OpenRoad Financing 0.1.0"
git push origin v0.1.0
```

3. Apply the same manual merge rule to every follow-up. Open a second PR from `main` into `develop` to bring back fixes and the merge history. If already synchronized, skip it. For conflicts, use a temporary branch from `develop`, merge `origin/main` into it and PR it into `develop`. Include hotfixes in any open release. Clean up the short-lived branches.

## 5. CI/CD by phase

- **P0** runs file and whitespace checks on PRs to both long-lived branches and pushes to them. Standard public GitHub-hosted runners are free. Keep PR jobs read-only and free of deployment credentials.
- **P3–P4** add the local checks above, coverage, image builds, Trivy, full-history Gitleaks and the SonarQube Cloud quality gate. Require each check after it passes on both targets. Pin actions to full commit SHAs. Keep required workflows running on docs PRs too.
- **P6** use [GitHub environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) and Azure OIDC. Build once on a tested main merge, stage by image digest, run migrations and smoke tests, then promote that digest for the matching tag. Restrict production to release tags and require a reviewer. If you are the only reviewer, allow self-approval. Verify the tag and digest before approving. Roll back to the previous tested image with a compatible schema.
