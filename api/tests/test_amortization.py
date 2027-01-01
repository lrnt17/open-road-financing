from datetime import date
from decimal import Decimal

import pytest

from amortization import amortize, flat_interest, split_amount


def test_split_amount_puts_remainder_in_last_installment():
    assert split_amount(Decimal("1000.00"), 3) == [
        Decimal("333.33"),
        Decimal("333.33"),
        Decimal("333.34"),
    ]


def test_split_amount_rounds_half_up():
    assert split_amount(Decimal("20.25"), 2) == [
        Decimal("10.13"),
        Decimal("10.12"),
    ]


def test_flat_interest_applies_rate_once_over_full_term():
    principal = Decimal("1000.00")
    term_rate = Decimal("0.03")

    assert flat_interest(principal, term_rate) == Decimal("30.00")


def test_flat_monthly_schedule_reconciles_and_keeps_the_original_due_day():
    schedule = amortize(
        Decimal("1000.00"),
        Decimal("0.03"),
        3,
        method="flat",
        frequency="monthly",
        start_date=date(2027, 1, 31),
    )
    rows = schedule.installments
    assert [row.due_date for row in rows] == [
        date(2027, 2, 28),
        date(2027, 3, 31),
        date(2027, 4, 30),
    ]
    assert [row.interest for row in rows] == [Decimal("10.00")] * 3
    assert [row.principal for row in rows] == [
        Decimal("333.33"),
        Decimal("333.33"),
        Decimal("333.34"),
    ]
    assert rows[-1].balance == Decimal("0.00")
    assert schedule.total_payable == Decimal("1030.00")
    assert schedule.effective_term_rate > Decimal("0.03")


def test_flat_weekly_schedule_carries_interest_remainder_across_new_year():
    schedule = amortize(
        Decimal("1000.00"),
        Decimal("0.01"),
        3,
        method="flat",
        frequency="weekly",
        start_date=date(2027, 12, 20),
    )
    rows = schedule.installments
    assert [row.due_date for row in rows] == [
        date(2027, 12, 27),
        date(2028, 1, 3),
        date(2028, 1, 10),
    ]
    assert [row.interest for row in rows] == [
        Decimal("3.33"),
        Decimal("3.33"),
        Decimal("3.34"),
    ]
    assert sum(row.amount_due for row in rows) == Decimal("1010.00")
    assert schedule.total_payable == Decimal("1010.00")
    assert rows[-1].balance == Decimal("0.00")


def test_declining_weekly_schedule_charges_only_on_opening_principal():
    schedule = amortize(
        Decimal("1000.00"),
        Decimal("0.03"),
        3,
        method="declining",
        frequency="weekly",
        start_date=date(2027, 1, 1),
    )
    rows = schedule.installments
    assert [row.due_date.day for row in rows] == [8, 15, 22]
    assert [row.interest for row in rows] == [
        Decimal("10.00"),
        Decimal("6.67"),
        Decimal("3.33"),
    ]
    assert [row.balance for row in rows] == [
        Decimal("666.67"),
        Decimal("333.34"),
        Decimal("0.00"),
    ]
    assert sum(row.amount_due for row in rows) == Decimal("1020.00")
    assert schedule.total_payable == Decimal("1020.00")
    assert schedule.effective_term_rate.quantize(Decimal("0.000001")) == Decimal(
        "0.030301"
    )


def test_declining_monthly_schedule_rounds_half_up_and_handles_leap_day():
    schedule = amortize(
        Decimal("20.25"),
        Decimal("0.20"),
        2,
        method="declining",
        frequency="monthly",
        start_date=date(2028, 1, 31),
    )
    rows = schedule.installments
    assert [row.due_date for row in rows] == [date(2028, 2, 29), date(2028, 3, 31)]
    assert [row.interest for row in rows] == [Decimal("2.03"), Decimal("1.01")]
    assert [row.balance for row in rows] == [Decimal("10.12"), Decimal("0.00")]
    assert sum(row.amount_due for row in rows) == Decimal("23.29")
    assert schedule.total_payable == Decimal("23.29")


def test_zero_interest_and_zero_down_payment_leave_only_the_unit_price():
    schedule = amortize(
        Decimal("20.25"),
        Decimal("0.00"),
        2,
        method="declining",
        frequency="weekly",
        start_date=date(2027, 1, 1),
    )
    assert schedule.total_payable == Decimal("20.25")
    assert schedule.effective_term_rate == Decimal("0.00")
    assert schedule.installments[-1].balance == Decimal("0.00")


def test_reject_float_principal_before_calculating_interest():
    with pytest.raises(TypeError, match="Decimal"):
        amortize(
            1000.0,  # Deliberately invalid input at the API boundary.
            Decimal("0.03"),
            3,
            method="flat",
            frequency="monthly",
            start_date=date(2027, 1, 1),
        )


def test_reject_schedule_if_rounding_would_make_last_payment_negative():
    with pytest.raises(ValueError, match="negative"):
        amortize(
            Decimal("0.03"),
            Decimal("0.00"),
            5,
            method="flat",
            frequency="weekly",
            start_date=date(2027, 1, 1),
        )
