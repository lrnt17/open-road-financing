# OpenRoad Financing: ERD (v1 draft)

Copy taken on 25 December 2026. 14 tables in PostgreSQL. Money is `NUMERIC`, the payment ledger is append-only and there are no penalty columns.

To see the diagram in VS Code, open the Markdown preview. If it shows as code, install an extension that adds Mermaid support.

```mermaid
erDiagram
  users {
    uuid id PK
    string email UK
    string password_hash
    string role
    bool is_active
    timestamp created_at
  }
  drivers {
    uuid id PK
    uuid user_id FK
    string full_name
    string mobile
    string address
    string toda_name
    string license_no
    timestamp created_at
  }
  units {
    uuid id PK
    string chassis_no UK
    string engine_no UK
    string make_model
    string plate_no
    numeric unit_price
    string status
    string or_cr_location
    string franchise_status
  }
  loan_products {
    uuid id PK
    string name
    string frequency
    int term_count
    numeric interest_rate
    string interest_method
  }
  loan_applications {
    uuid id PK
    uuid driver_id FK
    uuid unit_id FK
    uuid product_id FK
    numeric down_payment
    string status
    uuid decided_by FK
    timestamp decided_at
  }
  loans {
    uuid id PK
    uuid application_id FK
    numeric principal
    numeric total_payable
    date start_date
    string status
  }
  installments {
    uuid id PK
    uuid loan_id FK
    int seq_no
    date due_date
    numeric amount_due
    numeric amount_paid
    string status
  }
  payments {
    uuid id PK
    uuid loan_id FK
    numeric amount
    string method
    string reference_no
    string idempotency_key UK
    uuid reverses_id FK
    uuid recorded_by FK
    timestamp paid_at
  }
  payment_allocations {
    uuid id PK
    uuid payment_id FK
    uuid installment_id FK
    numeric amount
  }
  collection_notes {
    uuid id PK
    uuid loan_id FK
    string bucket
    string note
    date follow_up_date
    uuid created_by FK
  }
  repossession_cases {
    uuid id PK
    uuid loan_id FK
    string status
    date opened_on
    date closed_on
  }
  documents {
    uuid id PK
    uuid driver_id FK
    uuid loan_id FK
    string doc_type
    string storage_ref
    uuid uploaded_by FK
  }
  audit_log {
    uuid id PK
    uuid user_id FK
    string action
    string entity
    uuid entity_id
    json changes
    timestamp at
  }
  ai_call_log {
    uuid id PK
    uuid user_id FK
    string agent
    string prompt_ref
    string response_ref
    timestamp at
  }
  users ||--o| drivers : "driver login"
  users ||--o{ audit_log : "performs"
  users ||--o{ ai_call_log : "triggers"
  drivers ||--o{ loan_applications : "applies"
  units ||--o{ loan_applications : "financed in"
  loan_products ||--o{ loan_applications : "priced by"
  loan_applications ||--o| loans : "approved as"
  loans ||--|{ installments : "scheduled as"
  loans ||--o{ payments : "receives"
  payments ||--o{ payment_allocations : "split into"
  installments ||--o{ payment_allocations : "settled by"
  payments ||--o| payments : "reversed by"
  loans ||--o{ collection_notes : "followed up"
  loans ||--o| repossession_cases : "may open"
  drivers ||--o{ documents : "owns"
  loans ||--o{ documents : "has"
```

## Design rules

- A payment reversal is a new row that points to the original through `reverses_id`.
- `idempotency_key` stops the same payment being posted twice.
- `payment_allocations` splits a payment across installments, oldest first.
- Overdue buckets are worked out from `installments.due_date`.
- AI agents write only to `ai_call_log`, never to loan data.

## Known gaps to close before the first migration

The user stories need data that this draft does not yet hold.

| Story | Missing |
|---|---|
| US-01 | Refresh tokens, so that logout can cancel them |
| US-04 | Driver invitations with expiry and single use |
| US-07 | Dealer on the unit; brand and model as separate fields |
| US-08 | Chattel mortgage status; dated history of unit status changes |
| US-11 | Decision reason on the application |
| US-12 | Loan's own copy of product terms; amount paid to the dealer |
| US-13 | Principal, interest and balance per installment |
| US-24, US-28 | Settings for payment instructions and bucket limits |
| US-27 | Follow-up channel, outcome and promised payment date |
| US-29 | Dated repossession steps |
| US-05 | Confirm whether `license_no` is the required unique ID number |
