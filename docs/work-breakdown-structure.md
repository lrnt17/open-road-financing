# OpenRoad Financing: work breakdown structure

Copy taken on 25 December 2026. Three levels: phase, work package, task. 10 phases, 39 work packages, 150 tasks.

**To track status:** edit the Status cell with `Not started`, `In progress`, `Blocked` or `Done`. Totals do not recalculate in Markdown; update the phase summary by hand. Planned dates split each work package's range evenly, so treat them as rough.

## Phase summary

| Phase | Name | Start | End | Tasks | Done |
|---|---|---|---|---|---|
| P0 | Foundations | 14 Dec 2026 | 31 Dec 2026 | 15 | 0 |
| P1 | API and database | 04 Jan 2027 | 28 Feb 2027 | 25 | 0 |
| P2 | Docker and auth | 01 Mar 2027 | 31 Mar 2027 | 14 | 0 |
| P3 | CI pipeline | 01 Apr 2027 | 30 Apr 2027 | 12 | 0 |
| P4 | Frontend slice | 01 May 2027 | 30 Jun 2027 | 24 | 0 |
| P5 | Azure and Bicep | 01 Jul 2027 | 31 Jul 2027 | 16 | 0 |
| P6 | Continuous delivery | 01 Aug 2027 | 31 Aug 2027 | 10 | 0 |
| P7 | Observability | 01 Sep 2027 | 30 Sep 2027 | 10 | 0 |
| P8 | AI agents | 01 Oct 2027 | 15 Nov 2027 | 14 | 0 |
| P9 | Hardening | 16 Nov 2027 | 31 Dec 2027 | 10 | 0 |

## 0 Foundations (P0)

14 Dec 2026 to 31 Dec 2026

### 0.1 Decisions and governance

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 0.1.1 | Record ADR-001: OpenRoad supersedes Pangarap Motofinance |  | 14 Dec 2026 | 14 Dec 2026 | Not started |
| 0.1.2 | Archive the Pangarap repo and export its ERD and work breakdown |  | 15 Dec 2026 | 15 Dec 2026 | Not started |
| 0.1.3 | Write the lawyer question list and book the consult |  | 16 Dec 2026 | 16 Dec 2026 | Not started |
| 0.1.4 | Confirm a personal Azure subscription and set a budget alert |  | 17 Dec 2026 | 18 Dec 2026 | Not started |

### 0.2 Repository and tooling

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 0.2.1 | Create the open-road-financing GitHub repo with README and folders |  | 19 Dec 2026 | 19 Dec 2026 | In progress |
| 0.2.2 | Write AGENTS.md with stack, commands and money rules |  | 20 Dec 2026 | 20 Dec 2026 | Not started |
| 0.2.3 | Create docs/adr and docs/learning-log.md |  | 21 Dec 2026 | 21 Dec 2026 | Not started |
| 0.2.4 | Install Python 3.12+, uv and the VS Code Python and Codex extensions |  | 22 Dec 2026 | 22 Dec 2026 | Not started |
| 0.2.5 | Get one pytest passing |  | 23 Dec 2026 | 24 Dec 2026 | Not started |

### 0.3 Domain and first code

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 0.3.1 | Write the domain glossary |  | 25 Dec 2026 | 25 Dec 2026 | Not started |
| 0.3.2 | Draw ERD v1 |  | 26 Dec 2026 | 26 Dec 2026 | Not started |
| 0.3.3 | Hand-write the amortization function (flat and declining, Decimal) |  | 27 Dec 2026 | 27 Dec 2026 | Not started |
| 0.3.4 | Write 10 amortization tests |  | 28 Dec 2026 | 28 Dec 2026 | Not started |
| 0.3.5 | Add a FastAPI /health endpoint with a test |  | 29 Dec 2026 | 29 Dec 2026 | Not started |
| 0.3.6 | Phase 0 review: explain the amortization code aloud |  | 30 Dec 2026 | 31 Dec 2026 | Not started |

## 1 API and database (P1)

04 Jan 2027 to 28 Feb 2027

### 1.1 Project skeleton

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.1.1 | Structure the FastAPI app (routers, services, models) |  | 04 Jan 2027 | 04 Jan 2027 | Not started |
| 1.1.2 | Configure settings and environment variables |  | 05 Jan 2027 | 05 Jan 2027 | Not started |
| 1.1.3 | Set up ruff, type checking and pytest configuration |  | 06 Jan 2027 | 06 Jan 2027 | Not started |
| 1.1.4 | Run PostgreSQL locally in a container |  | 07 Jan 2027 | 08 Jan 2027 | Not started |

### 1.2 Database and migrations

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.2.1 | Model drivers, units and loan products |  | 09 Jan 2027 | 10 Jan 2027 | Not started |
| 1.2.2 | Model applications, loans, schedule rows and payments |  | 11 Jan 2027 | 13 Jan 2027 | Not started |
| 1.2.3 | Set up Alembic and the first migration |  | 14 Jan 2027 | 16 Jan 2027 | Not started |
| 1.2.4 | Add constraints, indexes and NUMERIC money columns |  | 17 Jan 2027 | 19 Jan 2027 | Not started |
| 1.2.5 | Prove the database rebuilds from empty |  | 20 Jan 2027 | 22 Jan 2027 | Not started |

### 1.3 Drivers, units and products

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.3.1 | Driver endpoints with validation and duplicate ID check | US-05 | 23 Jan 2027 | 25 Jan 2027 | Not started |
| 1.3.2 | Driver search with pagination | US-06 | 26 Jan 2027 | 29 Jan 2027 | Not started |
| 1.3.3 | Unit endpoints with unique engine and chassis numbers | US-07 | 30 Jan 2027 | 01 Feb 2027 | Not started |
| 1.3.4 | Loan product endpoints | US-09 | 02 Feb 2027 | 05 Feb 2027 | Not started |

### 1.4 Applications and loans

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.4.1 | Create an application with schedule preview | US-10 | 06 Feb 2027 | 07 Feb 2027 | Not started |
| 1.4.2 | Approve or reject an application with a reason | US-11 | 08 Feb 2027 | 10 Feb 2027 | Not started |
| 1.4.3 | Create a loan and disbursement from an approved application | US-12 | 11 Feb 2027 | 12 Feb 2027 | Not started |
| 1.4.4 | Generate and expose the repayment schedule | US-13 | 13 Feb 2027 | 15 Feb 2027 | Not started |

### 1.5 Payments ledger

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.5.1 | Record a payment with method and reference | US-17 | 16 Feb 2027 | 16 Feb 2027 | Not started |
| 1.5.2 | Add an idempotency key to payment requests | US-17 | 17 Feb 2027 | 18 Feb 2027 | Not started |
| 1.5.3 | Apply payments to the oldest installment first | US-18 | 19 Feb 2027 | 20 Feb 2027 | Not started |
| 1.5.4 | Reverse a payment as a new ledger row | US-20 | 21 Feb 2027 | 22 Feb 2027 | Not started |
| 1.5.5 | Test that payment and balance commit together | US-17 | 23 Feb 2027 | 24 Feb 2027 | Not started |

### 1.6 Seed data and review

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 1.6.1 | Write the synthetic data seed script | US-39 | 25 Feb 2027 | 25 Feb 2027 | Not started |
| 1.6.2 | Run the full loan lifecycle from the generated docs page |  | 26 Feb 2027 | 26 Feb 2027 | Not started |
| 1.6.3 | Update the learning log and explain transactions aloud |  | 27 Feb 2027 | 28 Feb 2027 | Not started |

## 2 Docker and auth (P2)

01 Mar 2027 to 31 Mar 2027

### 2.1 Containerize

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 2.1.1 | Write a multi-stage API Dockerfile and .dockerignore |  | 01 Mar 2027 | 02 Mar 2027 | Not started |
| 2.1.2 | Write Compose with API and PostgreSQL (volume, health check) |  | 03 Mar 2027 | 04 Mar 2027 | Not started |
| 2.1.3 | Run migrations as a one-shot service |  | 05 Mar 2027 | 06 Mar 2027 | Not started |
| 2.1.4 | Run containers as non-root with resource limits |  | 07 Mar 2027 | 08 Mar 2027 | Not started |
| 2.1.5 | Break the setup three ways and diagnose each |  | 09 Mar 2027 | 10 Mar 2027 | Not started |

### 2.2 Authentication

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 2.2.1 | Create the users table and hash passwords |  | 11 Mar 2027 | 12 Mar 2027 | Not started |
| 2.2.2 | Login endpoint returning an access token | US-01 | 13 Mar 2027 | 15 Mar 2027 | Not started |
| 2.2.3 | Refresh token rotation and logout | US-01 | 16 Mar 2027 | 17 Mar 2027 | Not started |
| 2.2.4 | Return one generic error for failed logins | US-01 | 18 Mar 2027 | 20 Mar 2027 | Not started |

### 2.3 Roles and audit

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 2.3.1 | Define owner, staff and driver roles | US-02 | 21 Mar 2027 | 22 Mar 2027 | Not started |
| 2.3.2 | Enforce role checks on every endpoint | US-02 | 23 Mar 2027 | 24 Mar 2027 | Not started |
| 2.3.3 | Test 401, 403 and 200 responses | US-02 | 25 Mar 2027 | 26 Mar 2027 | Not started |
| 2.3.4 | Write the append-only audit log | US-31 | 27 Mar 2027 | 28 Mar 2027 | Not started |
| 2.3.5 | Verify a clean clone runs with one command |  | 29 Mar 2027 | 31 Mar 2027 | Not started |

## 3 CI pipeline (P3)

01 Apr 2027 to 30 Apr 2027

### 3.1 Test and lint pipeline

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 3.1.1 | Add a GitHub Actions workflow for ruff and pytest |  | 01 Apr 2027 | 03 Apr 2027 | Not started |
| 3.1.2 | Add a coverage report and dependency caching |  | 04 Apr 2027 | 06 Apr 2027 | Not started |
| 3.1.3 | Build the container image in CI |  | 07 Apr 2027 | 09 Apr 2027 | Not started |

### 3.2 Security scanning

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 3.2.1 | Add Trivy image scanning |  | 10 Apr 2027 | 11 Apr 2027 | Not started |
| 3.2.2 | Add Gitleaks across the full history |  | 12 Apr 2027 | 14 Apr 2027 | Not started |
| 3.2.3 | Cross-check the history manually with git log -S |  | 15 Apr 2027 | 17 Apr 2027 | Not started |

### 3.3 SonarQube quality gate

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 3.3.1 | Create the SonarQube Cloud project and connect the repo |  | 18 Apr 2027 | 19 Apr 2027 | Not started |
| 3.3.2 | Send test coverage to SonarQube |  | 20 Apr 2027 | 21 Apr 2027 | Not started |
| 3.3.3 | Set the quality gate for new code | US-40 | 22 Apr 2027 | 23 Apr 2027 | Not started |
| 3.3.4 | Inject a bug and a coverage drop and confirm the gate fails | US-40 | 24 Apr 2027 | 26 Apr 2027 | Not started |

### 3.4 Branch protection

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 3.4.1 | Require all checks on main | US-40 | 27 Apr 2027 | 28 Apr 2027 | Not started |
| 3.4.2 | Add a pull request template and update the learning log |  | 29 Apr 2027 | 30 Apr 2027 | Not started |

## 4 Frontend slice (P4)

01 May 2027 to 30 Jun 2027

### 4.1 Web foundation

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 4.1.1 | Scaffold React, Vite and TypeScript |  | 01 May 2027 | 03 May 2027 | Not started |
| 4.1.2 | Generate the API client from OpenAPI |  | 04 May 2027 | 07 May 2027 | Not started |
| 4.1.3 | Build the login screen and token handling |  | 08 May 2027 | 10 May 2027 | Not started |
| 4.1.4 | Add an nginx container to Compose |  | 11 May 2027 | 14 May 2027 | Not started |

### 4.2 Staff screens

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 4.2.1 | Driver list, search and form | US-05, US-06 | 15 May 2027 | 17 May 2027 | Not started |
| 4.2.2 | Unit form | US-07 | 18 May 2027 | 21 May 2027 | Not started |
| 4.2.3 | Application form with schedule preview | US-10 | 22 May 2027 | 24 May 2027 | Not started |
| 4.2.4 | Owner approval screen | US-11 | 25 May 2027 | 28 May 2027 | Not started |
| 4.2.5 | Loan detail with schedule | US-13 | 29 May 2027 | 31 May 2027 | Not started |
| 4.2.6 | Record payment screen | US-17 | 01 Jun 2027 | 04 Jun 2027 | Not started |

### 4.3 Driver view

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 4.3.1 | Driver invitation flow | US-04 | 05 Jun 2027 | 06 Jun 2027 | Not started |
| 4.3.2 | Balance and next due screen | US-22 | 07 Jun 2027 | 09 Jun 2027 | Not started |
| 4.3.3 | Schedule and payment history | US-23 | 10 Jun 2027 | 11 Jun 2027 | Not started |
| 4.3.4 | Payment instructions page | US-24 | 12 Jun 2027 | 14 Jun 2027 | Not started |
| 4.3.5 | Data isolation tests for driver endpoints | US-25 | 15 Jun 2027 | 17 Jun 2027 | Not started |

### 4.4 Collections and extras

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 4.4.1 | Overdue list | US-26 | 18 Jun 2027 | 18 Jun 2027 | Not started |
| 4.4.2 | Follow-up log | US-27 | 19 Jun 2027 | 19 Jun 2027 | Not started |
| 4.4.3 | Disclosure and payment acknowledgement print views | US-14, US-19 | 20 Jun 2027 | 21 Jun 2027 | Not started |
| 4.4.4 | Daily collections by method | US-21 | 22 Jun 2027 | 22 Jun 2027 | Not started |
| 4.4.5 | Unit registration status history | US-08 | 23 Jun 2027 | 24 Jun 2027 | Not started |
| 4.4.6 | Automatic loan closure | US-15 | 25 Jun 2027 | 25 Jun 2027 | Not started |
| 4.4.7 | Staff account management | US-03 | 26 Jun 2027 | 27 Jun 2027 | Not started |
| 4.4.8 | Payoff amount for any date (Could) | US-16 | 28 Jun 2027 | 28 Jun 2027 | Not started |
| 4.4.9 | Walk one loan from application to first payment through the UI |  | 29 Jun 2027 | 30 Jun 2027 | Not started |

## 5 Azure and Bicep (P5)

01 Jul 2027 to 31 Jul 2027

### 5.1 Portal first

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 5.1.1 | Create a resource group and registry in the portal |  | 01 Jul 2027 | 01 Jul 2027 | Not started |
| 5.1.2 | Deploy one container by hand to Container Apps |  | 02 Jul 2027 | 03 Jul 2027 | Not started |
| 5.1.3 | Create a PostgreSQL Flexible Server in the portal |  | 04 Jul 2027 | 04 Jul 2027 | Not started |
| 5.1.4 | Create a Key Vault and a managed identity |  | 05 Jul 2027 | 06 Jul 2027 | Not started |
| 5.1.5 | Delete everything and note the cost |  | 07 Jul 2027 | 08 Jul 2027 | Not started |

### 5.2 Bicep modules

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 5.2.1 | Module: registry and Log Analytics |  | 09 Jul 2027 | 10 Jul 2027 | Not started |
| 5.2.2 | Module: Container Apps environment and apps |  | 11 Jul 2027 | 12 Jul 2027 | Not started |
| 5.2.3 | Module: PostgreSQL Flexible Server |  | 13 Jul 2027 | 14 Jul 2027 | Not started |
| 5.2.4 | Module: Key Vault and role assignments |  | 15 Jul 2027 | 16 Jul 2027 | Not started |
| 5.2.5 | Compose the main template with parameters |  | 17 Jul 2027 | 18 Jul 2027 | Not started |
| 5.2.6 | Run what-if, deploy and tear down with one command | US-41 | 19 Jul 2027 | 21 Jul 2027 | Not started |

### 5.3 Foundry spike

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 5.3.1 | Add a Foundry project and model deployment to Bicep |  | 22 Jul 2027 | 23 Jul 2027 | Not started |
| 5.3.2 | Call the Responses API once from Python with Entra ID |  | 24 Jul 2027 | 25 Jul 2027 | Not started |
| 5.3.3 | Decide document storage | US-30 | 26 Jul 2027 | 28 Jul 2027 | Not started |

### 5.4 Cost control

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 5.4.1 | Trigger the budget alert as a test |  | 29 Jul 2027 | 29 Jul 2027 | Not started |
| 5.4.2 | Write the teardown script | US-41 | 30 Jul 2027 | 31 Jul 2027 | Not started |

## 6 Continuous delivery (P6)

01 Aug 2027 to 31 Aug 2027

### 6.1 Azure login from GitHub

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 6.1.1 | Configure the OIDC federated credential |  | 01 Aug 2027 | 02 Aug 2027 | Not started |
| 6.1.2 | Create staging and production environments |  | 03 Aug 2027 | 05 Aug 2027 | Not started |
| 6.1.3 | Move settings into Key Vault |  | 06 Aug 2027 | 08 Aug 2027 | Not started |

### 6.2 Deploy pipeline

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 6.2.1 | Push the image to the registry on merge |  | 09 Aug 2027 | 11 Aug 2027 | Not started |
| 6.2.2 | Deploy to staging automatically |  | 12 Aug 2027 | 15 Aug 2027 | Not started |
| 6.2.3 | Run migrations during deployment |  | 16 Aug 2027 | 18 Aug 2027 | Not started |
| 6.2.4 | Add a smoke test after deploy |  | 19 Aug 2027 | 22 Aug 2027 | Not started |

### 6.3 Production gate and rollback

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 6.3.1 | Add manual approval for production |  | 23 Aug 2027 | 25 Aug 2027 | Not started |
| 6.3.2 | Rehearse a rollback |  | 26 Aug 2027 | 28 Aug 2027 | Not started |
| 6.3.3 | Update the learning log and review cost |  | 29 Aug 2027 | 31 Aug 2027 | Not started |

## 7 Observability (P7)

01 Sep 2027 to 30 Sep 2027

### 7.1 Metrics and logs

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 7.1.1 | Add structured logging with request IDs |  | 01 Sep 2027 | 03 Sep 2027 | Not started |
| 7.1.2 | Expose a metrics endpoint |  | 04 Sep 2027 | 06 Sep 2027 | Not started |
| 7.1.3 | Send logs to Log Analytics |  | 07 Sep 2027 | 09 Sep 2027 | Not started |

### 7.2 Grafana setup

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 7.2.1 | Run Grafana in Compose with data sources |  | 10 Sep 2027 | 12 Sep 2027 | Not started |
| 7.2.2 | Create a read-only database user | US-32 | 13 Sep 2027 | 16 Sep 2027 | Not started |

### 7.3 Dashboards and alerts

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 7.3.1 | Operations dashboard: latency and errors | US-33 | 17 Sep 2027 | 18 Sep 2027 | Not started |
| 7.3.2 | Business dashboard: financed, balance, collections | US-32 | 19 Sep 2027 | 21 Sep 2027 | Not started |
| 7.3.3 | Overdue buckets and portfolio at risk | US-28 | 22 Sep 2027 | 24 Sep 2027 | Not started |
| 7.3.4 | Add one alert and force a failure to test it | US-33 | 25 Sep 2027 | 27 Sep 2027 | Not started |
| 7.3.5 | Check dashboard figures against SQL | US-32 | 28 Sep 2027 | 30 Sep 2027 | Not started |

## 8 AI agents (P8)

01 Oct 2027 to 15 Nov 2027

### 8.1 Agent foundations

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.1.1 | Design the agent module and log every call |  | 01 Oct 2027 | 03 Oct 2027 | Not started |
| 8.1.2 | Connect the Foundry client with managed identity |  | 04 Oct 2027 | 06 Oct 2027 | Not started |
| 8.1.3 | Write the agent rules: no approval, no sending, no writes | US-38 | 07 Oct 2027 | 10 Oct 2027 | Not started |

### 8.2 Policy assistant

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.2.1 | Prepare synthetic loan terms and procedure documents |  | 11 Oct 2027 | 14 Oct 2027 | Not started |
| 8.2.2 | Ground answers in those documents with citations | US-34 | 15 Oct 2027 | 19 Oct 2027 | Not started |
| 8.2.3 | Say it does not know when no source exists | US-34 | 20 Oct 2027 | 24 Oct 2027 | Not started |

### 8.3 Application checker and drafter

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.3.1 | Application checker returns a checklist | US-35 | 25 Oct 2027 | 29 Oct 2027 | Not started |
| 8.3.2 | Collections drafter with tone rules | US-36 | 30 Oct 2027 | 03 Nov 2027 | Not started |

### 8.4 Portfolio Q&A

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.4.1 | Build a read-only query tool and role | US-37 | 04 Nov 2027 | 05 Nov 2027 | Not started |
| 8.4.2 | Show the query used with each answer | US-37 | 06 Nov 2027 | 07 Nov 2027 | Not started |

### 8.5 Guardrails and evaluation

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.5.1 | Test that an agent refuses to approve a loan | US-38 | 08 Nov 2027 | 08 Nov 2027 | Not started |
| 8.5.2 | Build a 20-question test set and pass it | US-34 | 09 Nov 2027 | 10 Nov 2027 | Not started |
| 8.5.3 | Review agent logs for leaks and errors | US-38 | 11 Nov 2027 | 12 Nov 2027 | Not started |

### 8.6 Repossession case

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 8.6.1 | Repossession case tracking (Could) | US-29 | 13 Nov 2027 | 15 Nov 2027 | Not started |

## 9 Hardening (P9)

16 Nov 2027 to 31 Dec 2027

### 9.1 Data protection and security

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 9.1.1 | Test backup and restore |  | 16 Nov 2027 | 18 Nov 2027 | Not started |
| 9.1.2 | Add rate limits |  | 19 Nov 2027 | 22 Nov 2027 | Not started |
| 9.1.3 | Review dependencies and secrets |  | 23 Nov 2027 | 26 Nov 2027 | Not started |
| 9.1.4 | Review audit log coverage | US-31 | 27 Nov 2027 | 30 Nov 2027 | Not started |

### 9.2 Operations

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 9.2.1 | Write the runbook for deploy, rollback and restore |  | 01 Dec 2027 | 04 Dec 2027 | Not started |
| 9.2.2 | Load test the main flows |  | 05 Dec 2027 | 09 Dec 2027 | Not started |
| 9.2.3 | Review cost and teardown |  | 10 Dec 2027 | 14 Dec 2027 | Not started |

### 9.3 Pilot decision

| ID | Task | Stories | Start | End | Status |
|---|---|---|---|---|---|
| 9.3.1 | Confirm the legal path with counsel |  | 15 Dec 2027 | 19 Dec 2027 | Not started |
| 9.3.2 | Review every Must and Should story against its acceptance criteria |  | 20 Dec 2027 | 25 Dec 2027 | Not started |
| 9.3.3 | Record the go or no-go decision |  | 26 Dec 2027 | 31 Dec 2027 | Not started |
