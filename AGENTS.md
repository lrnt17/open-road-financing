# OpenRoad Financing

A loan-management proof of concept for tricycle drivers. Use synthetic data only.
Never put real borrower data or credentials in code, tests, logs or AI prompts.

## Project layout and planned stack

- `api/` — Python 3.12+, uv, FastAPI, SQLAlchemy, Alembic, Pydantic and PostgreSQL.
- `web/` — React, Vite and TypeScript.
- `infra/` — Azure resources defined in Bicep.
- `docs/` — Read the relevant user stories, ERD and decision records before changing behavior.
- `.github/` — GitHub Actions workflows and the pull request template.

## Checks

Run the checks that apply to the change. Stop on failure and report any checks
you could not run.

- From the root, inspect `git status --short`, then run `git diff --cached --check`
  and `git diff --cached` after staging. For docs, preview Markdown and check links.
- From `api/`, once Python tooling is configured, run `uv run ruff check .`,
  `uv run ruff format --check .` and `uv run pytest`.
- From the root, once the API Dockerfile exists, run
  `docker build -t open-road-financing-api:local ./api`.
- From `web/`, once the npm lockfile and scripts exist, run `npm ci`,
  `npm run lint` and `npm run build`.

## Money and repayments

- Use Python `Decimal` and PostgreSQL `NUMERIC` for money. Never use floats.
  Construct decimal amounts from strings, for example `Decimal("125.50")`.
- Write a failing test before changing interest or repayment schedule math.
- Support weekly and monthly repayments, flat and declining-balance interest,
  and a zero down payment. Always show the effective rate.
- Confirm rounding rules before implementing them. Test that installments
  add up to the agreed total.
- Apply payments to the oldest unpaid installment first. Never add late penalties.
- Keep the payment ledger append-only. Correct a payment by adding a reversal
  that references the original through `reverses_id`.

## Gitflow and review

- Follow `docs/github.md`. Start routine work from `develop` and target `develop`
  in the pull request. Keep each PR focused on one concern.
- Get independent review before merging changes to authentication, secret
  handling or infrastructure.
- Only the user merges PRs on GitHub, including release and sync PRs. Agents
  must never merge PRs, enable auto-merge, queue merges or bypass branch rules.
  After a verified merge, follow the guide for safe branch cleanup.
