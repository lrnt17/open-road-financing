# OpenRoad Financing domain glossary

Use these terms when writing user stories, naming fields and designing tests.
The [user stories](user-stories.md) describe the expected behavior. The
[draft ERD](erd.md) maps these terms to records and lists gaps in the model.

## People and collateral

| Term | Meaning in OpenRoad |
| --- | --- |
| Driver (borrower) | The person who applies for financing and repays the loan. A driver can view only their own loan data. |
| Staff | The loan officer or cashier who prepares applications, records payments and follows up on missed installments. |
| Owner | The person who sets loan terms, decides applications and authorizes payment reversals. |
| Unit | The tricycle being financed: a motorcycle with sidecar, identified by its engine and chassis numbers. |
| Dealer | The seller who receives the disbursement for the unit. |
| Collateral | The unit securing the loan. Staff track the chattel mortgage, plate, franchise status and who holds the registration documents. |
| OR/CR | The unit's Official Receipt and Certificate of Registration. A payment acknowledgement is a separate document given to the driver. |

## From application to loan

[Drivers and units](user-stories.md#drivers-and-units) and [applications and loans](user-stories.md#applications-and-loans) cover US-05 to US-16.

| Term | Meaning in OpenRoad |
| --- | --- |
| Loan product | A reusable set of terms: installment count, frequency (weekly or monthly), interest rate and interest method. |
| Application | A request linking a driver, a unit and a product. The owner records an approval or rejection with a reason. |
| Unit price | The full purchase price before the driver's contribution. |
| Down payment | The driver's upfront contribution. Zero is allowed. |
| Amount financed (original principal) | Unit price minus down payment. This is the amount the driver borrows before interest. |
| Loan | The repayment obligation created from an approved application. It keeps a copy of the agreed terms even if the product changes later. |
| Disbursement | The amount actually paid to the dealer and the date it was paid. Record this separately from the driver's principal. |
| Flat interest | Interest calculated on the original principal throughout the term. |
| Declining-balance interest | Interest calculated on the principal still unpaid for each period. |
| Effective rate | The borrowing cost expressed as a rate that accounts for the timing and amounts of repayments. Show it with the schedule preview. |
| Total payable | Original principal plus agreed interest across the full schedule. |
| Amortization | How the driver repays principal and interest over a series of installments. Only the principal portion reduces the principal balance. |
| Repayment schedule | The list of installments. Each row shows a due date, principal portion, interest portion and remaining principal balance. |
| Installment | One scheduled repayment. Its amount due is the principal and interest for that row. |
| Outstanding balance | The amount left to pay across the schedule after payments and reversals. It includes scheduled interest. |
| Payoff amount | The amount needed to settle on a particular date. The owner still needs to agree on the early settlement rule (US-16). |

**Example (synthetic).** A ₱100,000 unit with a ₱10,000 down payment gives
₱90,000 in original principal. If agreed interest totals ₱9,000, the installments
must add up to ₱99,000. With zero down payment, the original principal would be
₱100,000. The down payment is deducted only once.

## Payments and corrections

[US-17 to US-21](user-stories.md#payments) describe the payment ledger.

| Term | Meaning in OpenRoad |
| --- | --- |
| Payment | Money received from the driver. Staff record cash directly or verify GCash or QR Ph in the wallet and enter the reference number. |
| Reference number | The external transaction identifier staff use to reconcile a digital payment. |
| Idempotency key | An identifier for one payment submission. A retry with the same key records the payment only once. |
| Allocation | The part of a payment applied to one installment. Start with the oldest unpaid installment and carry any excess to the next one. |
| Payment ledger | The append-only history of payments and reversals. Posted entries stay intact. |
| Reversal | A new entry that cancels a mistaken payment and restores the balance. The owner records the reason. The entry points to the original payment. |
| Audit log | A separate history of who changed what and when, including approvals and reversals (US-31). |

**Example (synthetic).** The oldest installment has ₱300 left to pay and the next
has ₱500. Staff record one ₱650 payment. Two allocations apply ₱300 to the first
and ₱350 to the second. The first is paid in full and the second has ₱150 left.

## Collections and closure

[US-26 to US-29](user-stories.md#collections-and-overdue) describe how staff follow up.

- **Overdue amount:** The unpaid portion of installments whose due dates have
  passed. Future installments count toward the outstanding balance but are
  excluded from the overdue amount. Lateness adds no penalty or extra interest.
- **Overdue bucket:** A range of days overdue used to group accounts for follow-up.
  The owner can change the ranges, for example 1–30, 31–60 and 61 or more days.
- **Collection note:** A dated follow-up entry with the channel, outcome and any
  promise to pay. A promise leaves the balance unchanged.
- **Repossession case:** A case opened by the owner to track dated steps to recover a unit.
- **Loan closure and unit release:** A zero balance closes the loan. Staff still
  track the remaining steps to release the unit. Any unpaid balance blocks release (US-08, US-15).

The [confirmation checklist](user-stories.md#to-confirm-before-building) tracks
the proposed allocation order, bucket limits and early payoff rule. Confirm these
with the owner before implementing them.
