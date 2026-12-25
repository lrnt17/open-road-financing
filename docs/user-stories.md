# OpenRoad Financing: user stories

Copy taken on 25 December 2026. 41 stories, four roles, proof of concept on synthetic data.

OpenRoad funds the full unit price. The driver may add a down payment, which can be zero. Loans are repaid weekly or monthly with interest and no late-payment penalties. Payments arrive as cash, GCash or QR Ph, and staff record them.

## Roles

| Role | Who | Does |
|---|---|---|
| Owner | Decision-maker | Approves applications, defines loan products, manages users, reverses payments, reads dashboards and the audit log |
| Staff | Loan officer or cashier | Registers drivers and units, prepares applications, records payments, follows up overdue loans |
| Driver | Borrower | Views own balance, schedule, payment history and how to pay; read-only |
| Developer | Project developer | Owns enabler stories: test data, quality gates, environments |

**Priority:** *Must* is needed for the first end-to-end loan, *Should* before the pilot go or no-go decision, *Could* after. **Phase** points to the roadmap (P0 to P9).

## Access and roles

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-01 | As staff, I want to log in with email and password, so that only authorised people see loan data. | A wrong login returns one generic error; success returns a short-lived access token and a refresh token; logout invalidates the refresh token | 2 | Must |
| US-02 | As the owner, I want owner, staff and driver roles, so that each person sees only what they need. | Staff cannot manage users or products; a driver reaches only their own data; unauthenticated calls return 401 and forbidden calls 403 | 2 | Must |
| US-03 | As the owner, I want to create, deactivate and reset staff accounts, so that access follows who works here. | A deactivated user cannot log in; every change is written to the audit log | 4 | Should |
| US-04 | As staff, I want to invite a driver to the driver view, so that they can check their own balance. | The invitation link is single-use and expires; the driver sets a password; the account links to exactly one driver record | 4 | Must |

## Drivers and units

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-05 | As staff, I want to register a driver with contact details, address, ID and franchise details, so that every loan has a borrower. | Required fields validated; a duplicate ID number is rejected; only synthetic data in this proof of concept | 1 | Must |
| US-06 | As staff, I want to search drivers by name, phone or ID, so that I find a record quickly. | Partial matches work; results are paginated | 1 | Must |
| US-07 | As staff, I want to register a motorcycle with sidecar, with brand, model, engine and chassis numbers, price and dealer, so that the collateral is identified. | Engine and chassis numbers are unique; price stored with two decimals | 1 | Must |
| US-08 | As staff, I want to record chattel mortgage, OR and CR custody, plate and franchise status for a unit, so that we know our security position. | Each status change keeps its date and user; a unit cannot be marked released while its loan has a balance | 4 | Should |

## Applications and loans

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-09 | As the owner, I want to define loan products with term, weekly or monthly frequency, rate and flat or declining-balance method, so that terms are consistent. | Changing a product does not change existing loans; the product shows its effective rate | 1 | Must |
| US-10 | As staff, I want to create an application for a driver and a unit with the unit price and an optional driver down payment, so that the owner can review it. | Financed amount = unit price minus down payment; down payment may be zero; a schedule preview with the effective rate shows before submission | 1 | Must |
| US-11 | As the owner, I want to approve or reject an application with a reason, so that credit decisions are traceable. | Only the owner can decide; decision, reason, user and time are logged; a rejected application cannot create a loan | 1 | Must |
| US-12 | As the owner, I want an approved application to become an active loan with a disbursement date, so that the funded unit is tracked from day one. | The loan copies the product terms at approval; status is active; the disbursement records the amount paid to the dealer | 1 | Must |
| US-13 | As staff, I want to see the full repayment schedule, so that I can explain it to the driver. | Each row shows due date, principal, interest and balance; totals match the financed amount plus interest to the cent; both interest methods are unit-tested | 1 | Must |
| US-14 | As staff, I want a printable disclosure of amount financed, finance charge, effective rate and schedule, so that the driver sees the full cost before signing. | Print view includes all four items; figures match the schedule exactly | 4 | Should |
| US-15 | As staff, I want a loan to close automatically at zero balance, so that finished loans leave the active list. | Status becomes closed; the unit shows the release steps still to do | 4 | Should |
| US-16 | As staff, I want a payoff amount for any date, so that a driver can settle early. | Payoff rule agreed with the owner; the figure is shown with its breakdown | 4 | Could |

## Payments

Staff confirm a GCash or QR Ph payment in the wallet and enter its reference number. There is no live payment gateway.

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-17 | As staff, I want to record a payment by cash, GCash or QR Ph, so that the balance stays accurate. | Method and amount required; GCash and QR Ph need a reference number; the payment and the balance update commit together; a repeated submission with the same key creates one payment | 1 | Must |
| US-18 | As staff, I want payments applied to the oldest unpaid installment first, so that the schedule stays predictable. | Partial payments allowed; an overpayment carries to the next installments; no penalty or extra interest is ever added | 1 | Must |
| US-19 | As staff, I want a payment acknowledgement to hand to the driver, so that they have proof of payment. | Shows loan, amount, method, reference, date and new balance; this is an acknowledgement, not an official receipt | 4 | Should |
| US-20 | As the owner, I want to reverse a mistaken payment with a reason, so that the ledger stays correct. | The reversal is a new ledger row; the original is never edited; the balance is restored; user and reason are logged | 1 | Must |
| US-21 | As staff, I want the day's collections by method, so that I can reconcile cash and e-wallets. | Totals for a chosen date by cash, GCash and QR Ph; each total lists its payments | 4 | Should |

## Driver view

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-22 | As a driver, I want to see my outstanding balance, next due date and amount, so that I know what to pay. | Shows only my own loan; the figures match what staff see | 4 | Must |
| US-23 | As a driver, I want to see my schedule and payment history, so that I can check what I have paid. | Each payment shows date, amount, method and reference | 4 | Must |
| US-24 | As a driver, I want to see how to pay by cash, GCash or QR Ph, so that I pay correctly. | The owner maintains the instructions; they show with my loan reference | 4 | Should |
| US-25 | As the owner, I want drivers blocked from other drivers' data, so that borrower privacy holds. | A request for another driver's loan returns 403 or 404; an automated test covers every driver endpoint | 4 | Must |

## Collections and overdue

No late-payment penalties apply. Overdue loans are tracked and followed up, never charged extra.

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-26 | As staff, I want a list of overdue installments with days overdue, amount due and the driver's phone, so that I can follow up. | Sorted by days overdue; filterable by bucket; no penalty is added | 4 | Must |
| US-27 | As staff, I want to log each follow-up with date, channel, outcome and promised payment date, so that history is visible. | Entries are append-only; the latest promise shows on the overdue list | 4 | Should |
| US-28 | As the owner, I want loans grouped by days overdue (1 to 30, 31 to 60, 61 or more), so that I see the portfolio at risk. | Bucket limits are settings; the counts match a SQL check | 7 | Should |
| US-29 | As the owner, I want to open a repossession case for a loan, so that recovery steps and the unit's status are tracked. | The case has a status and dated steps; the unit status follows it; every step is logged | 8 | Could |

## Documents, audit and reporting

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-30 | As staff, I want to attach documents to a driver, unit or loan, so that records are complete. | File types and sizes are limited; the file store is chosen in Phase 5; synthetic files only | 5 | Could |
| US-31 | As the owner, I want every create, update, approval and reversal logged with user, time and before and after values, so that changes are traceable. | The log is append-only and readable only by the owner | 2 | Must |
| US-32 | As the owner, I want a Grafana dashboard of total financed, outstanding balance, collections this month and portfolio at risk, so that I see the business at a glance. | Figures match SQL checks; the dashboard reads through a read-only database user | 7 | Should |
| US-33 | As the developer, I want an operations dashboard of latency and errors with one alert, so that I know when the app fails. | A forced failure appears within a minute and fires the alert | 7 | Should |

## AI agents

Agents assist staff and the owner. They never decide credit, never send messages and never write to loan data.

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-34 | As staff, I want to ask about loan terms and procedures and get an answer with its source passage, so that I answer drivers consistently. | Every answer cites a document; with no source it says it does not know; inputs and outputs are logged | 8 | Should |
| US-35 | As staff, I want an agent to flag missing or inconsistent application fields, so that applications are complete before review. | Produces a checklist only; never approves or rejects; output is logged | 8 | Should |
| US-36 | As staff, I want a drafted reminder for an overdue driver, so that my messages are consistent and respectful. | Mentions only amount and due date; no threats; staff edit and send it themselves | 8 | Should |
| US-37 | As the owner, I want to ask portfolio questions in plain language, so that I get answers without writing SQL. | Runs read-only queries through a read-only role; shows the query used; cannot change data | 8 | Could |
| US-38 | As the owner, I want agents unable to approve credit or send messages, so that people stay in control. | A test asks an agent to approve a loan and it refuses; all agent calls are logged | 8 | Must |

## Developer enablers

| ID | Story | Acceptance criteria | Phase | Priority |
|---|---|---|---|---|
| US-39 | As the developer, I want one command that seeds synthetic drivers, units, loans and payments, so that I test without real data. | Repeatable on an empty database; names are obviously fake | 1 | Must |
| US-40 | As the developer, I want merges blocked on failing tests, scans or the SonarQube quality gate, so that quality does not slip. | Branch protection requires all checks; a deliberate failure blocks a merge | 3 | Must |
| US-41 | As the developer, I want staging to deploy and tear down from one command, so that Azure cost stays low. | Bicep what-if reviewed before each change; teardown leaves no billable resources | 5 | Must |

## Out of scope

- Live GCash or QR Ph payment gateway; staff enter payments by hand
- Late-payment penalties
- Sending SMS or email; staff send messages themselves
- Credit-scoring models; the owner decides every application
- Official receipt issuance and accounting integration
- Real borrower data and a mobile app

## To confirm before building

- [ ] **Payment allocation (US-18):** oldest unpaid installment first, with partial payments allowed
- [ ] **Overdue buckets (US-28):** 1 to 30, 31 to 60 and 61 or more days
- [ ] **Payoff rule (US-16):** how early settlement is computed; can wait until Phase 4
- [ ] **Document storage (US-30):** decide in Phase 5 with the Azure design
