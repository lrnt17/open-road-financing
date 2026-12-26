from calendar import monthrange
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from typing import Literal

CENT = Decimal("0.01")


@dataclass(frozen=True)
class Installment:
    due_date: date
    principal: Decimal
    interest: Decimal
    balance: Decimal

    @property
    def amount_due(self) -> Decimal:
        return self.principal + self.interest


@dataclass(frozen=True)
class Schedule:
    installments: tuple[Installment, ...]
    effective_term_rate: Decimal

    @property
    def total_payable(self) -> Decimal:
        return sum((row.amount_due for row in self.installments), Decimal("0.00"))


def split_amount(amount: Decimal, count: int) -> list[Decimal]:
    regular = (amount / count).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    regular_count = count - 1
    final = amount - regular * regular_count
    return [regular] * regular_count + [final]


def flat_interest(principal: Decimal, term_rate: Decimal) -> Decimal:
    """Apply the full-term rate once to the original financed amount."""
    return (principal * term_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _due_date(start: date, period: int, frequency: str) -> date:
    if frequency == "weekly":
        return start + timedelta(weeks=period)
    # Anchor each month to the original day so February doesn't shift March.
    years, month = divmod(start.month - 1 + period, 12)
    year = start.year + years
    last_day = monthrange(year, month + 1)[1]
    return date(year, month + 1, min(start.day, last_day))


def _effective_term_rate(principal: Decimal, rows: list[Installment]) -> Decimal:
    """Find the periodic yield of the rounded cash flows and compound over the term."""
    low = Decimal("0.00")
    high = sum(row.interest for row in rows) / principal
    if high == 0:
        return low

    # At the correct yield, paying the scheduled amounts leaves zero debt.
    for _ in range(96):
        rate = (low + high) / 2
        if rate == low or rate == high:
            break
        balance = principal
        for row in rows:
            balance = balance * (1 + rate) - row.amount_due
        if balance > 0:
            high = rate
        else:
            low = rate
    return (1 + rate) ** len(rows) - 1


def amortize(
    principal: Decimal,
    term_rate: Decimal,
    count: int,
    *,
    method: Literal["flat", "declining"],
    frequency: Literal["weekly", "monthly"],
    start_date: date,
) -> Schedule:
    """Split financed principal equally, adjusting the last installment for cents.

    Principal already excludes any down payment. The first payment falls one
    period after start_date. Both input and effective rates cover the full term.
    """
    if not isinstance(principal, Decimal) or not isinstance(term_rate, Decimal):
        raise TypeError("principal and term_rate must be Decimal values")
    if (
        not principal.is_finite()
        or principal <= 0
        or principal != principal.quantize(CENT)
    ):
        raise ValueError("principal must be positive and exact to the cent")
    if not term_rate.is_finite() or term_rate < 0:
        raise ValueError("term_rate must be finite and nonnegative")
    if type(count) is not int or count < 1:
        raise ValueError("count must be a positive integer")
    if method not in ("flat", "declining") or frequency not in ("weekly", "monthly"):
        raise ValueError("unknown interest method or repayment frequency")

    portions = split_amount(principal, count)
    if method == "flat":
        charges = split_amount(flat_interest(principal, term_rate), count)
    else:
        period_rate = term_rate / count

    balance = principal
    rows = []
    for period, portion in enumerate(portions, start=1):
        if method == "flat":
            interest = charges[period - 1]
        else:
            interest = (balance * period_rate).quantize(CENT, rounding=ROUND_HALF_UP)
        if portion < 0 or interest < 0:
            raise ValueError("rounding would produce a negative installment component")
        balance -= portion
        rows.append(
            Installment(
                _due_date(start_date, period, frequency), portion, interest, balance
            )
        )

    return Schedule(tuple(rows), _effective_term_rate(principal, rows))
