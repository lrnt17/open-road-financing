# OpenRoad Financing

A web-based loan-management app that helps tricycle drivers get their own motorcycle with sidecar through a family business.

**Status:** proof of concept, planning stage (Phase 0). Synthetic data only.

## Background

Many tricycle drivers cannot pay for their own unit up front. OpenRoad funds the full unit price, and the driver repays weekly or monthly, with interest, on agreed terms. The interest is how the business earns from the service. The app keeps track of every driver, unit, schedule, payment and overdue account.

The project is also a deliberate way to learn a new stack from the fundamentals, over December 2026 to December 2027 at about 8 to 10 hours a week.

OpenRoad succeeds an earlier approach, Pangarap Motofinance.

## Business rules

- OpenRoad funds the full unit price. A driver may add an optional down payment, which can be zero.
- The financed unit is the collateral. Chattel mortgage, OR/CR custody, plate and franchise status are core loan data.
- Repayment is weekly or monthly. Interest is flat or declining-balance, and the effective rate is always shown.
- Payments are cash, GCash or QR Ph, recorded by staff. There is no payment gateway.
- There are no late-payment penalties.
- Payments apply to the oldest unpaid installment first. The payment ledger is append-only; a mistake is fixed with a reversal row.

## Users

| Role | Does |
|---|---|
| Owner | Approves applications, sets loan products, manages users, reverses payments |
| Staff | Registers drivers and units, prepares applications, records payments, follows up |
| Driver | Views own balance, schedule and payment history (read-only) |

## AI features

Agents built on Microsoft Foundry help with policy questions, application completeness checks, reminder drafts and portfolio questions.

**Agents never approve credit, never send messages and never write loan data.** Every call is logged.

## Planned tech stack

| Area | Tools |
|---|---|
| API | Python, FastAPI, SQLAlchemy, Alembic, Pydantic |
| Database | PostgreSQL |
| Web | React, Vite, TypeScript |
| Quality | pytest, ruff, SonarQube Cloud, Trivy, Gitleaks |
| Delivery | Docker, GitHub Actions |
| Cloud | Azure Container Apps, Container Registry, Key Vault, PostgreSQL Flexible Server, Bicep |
| Monitoring | Grafana |
| AI | Microsoft Foundry (`azure-ai-projects` v2) |

## Data model

`users`, `drivers`, `units`, `loan_products`, `loan_applications`, `loans`, `installments`, `payments`, `payment_allocations`, `collection_notes`, `repossession_cases`, `documents`, `audit_log`, `ai_call_log`

## Roadmap

| Phase | Focus | Dates |
|---|---|---|
| P0 | Foundations | 14 Dec to 31 Dec 2026 |
| P1 | API and database | 4 Jan to 28 Feb 2027 |
| P2 | Docker and auth | Mar 2027 |
| P3 | CI pipeline | Apr 2027 |
| P4 | Frontend slice | May to Jun 2027 |
| P5 | Azure and Bicep | Jul 2027 |
| P6 | Continuous delivery | Aug 2027 |
| P7 | Observability | Sep 2027 |
| P8 | AI agents | 1 Oct to 15 Nov 2027 |
| P9 | Hardening | 16 Nov to 31 Dec 2027 |

## Project documents

- [Domain glossary](docs/domain-glossary.md)
- [User stories](docs/user-stories.md)
- [Work breakdown structure](docs/work-breakdown-structure.md)
- [ERD](docs/erd.md)
- [GitHub setup and daily Gitflow routine](docs/github.md)
- [ADR-001](docs/adr/001-openroad-supersedes-pangarap.md) and [other decisions](docs/adr/)
- [Learning log](docs/learning-log.md) — one entry per phase

## Working rules

These apply to people and to coding assistants such as Codex.

- Money is `Decimal` in Python and `NUMERIC` in PostgreSQL, never a float.
- Any change to interest or schedule math needs a test first.
- Secrets, authentication logic and infrastructure changes are never merged unreviewed.
- No real borrower data in code, tests, logs or AI prompts.
- Small pull requests, one concern each.

## Before real use

This is not ready for real borrowers. Lending to the public in the Philippines is regulated, including SEC authority to operate, Truth in Lending disclosures and the Data Privacy Act. Get legal advice before onboarding anyone.
