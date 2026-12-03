"""Lesson 13, answer: count each late quarter's months from its own due date.

This is another reading of RA 7160, Sec. 255: 2% for each month or part of a month after
the quarter's deadline. Paid on August 10, 2027, Q1 (due March 31) is late in April, May,
June, July and part of August: 5 months, 10%. Q2 (due June 30) is late 2 months, 4%.
"""

from datetime import date
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

CENTAVO = Decimal("0.01")


def split_in_four(yearly):
    first = (yearly / 4).quantize(CENTAVO, rounding=ROUND_DOWN)
    return [first, first, first, yearly - 3 * first]


def due_dates(year):
    return [date(year, 3, 31), date(year, 6, 30), date(year, 9, 30), date(year, 12, 31)]


def months_after(due, paid_on):
    """Months or parts of a month from the due date to the day of payment, at most 36.

    This simple count works because every due date is the last day of its month.
    """
    months = (paid_on.year - due.year) * 12 + (paid_on.month - due.month)
    return min(months, 36)


paid_on = date(2027, 8, 10)
interest = Decimal("0")
for number, (amount, due) in enumerate(zip(split_in_four(Decimal("3938.14")), due_dates(2027)), start=1):
    if paid_on > due:
        m = months_after(due, paid_on)
        interest += amount * Decimal("0.02") * m
        print(f"Q{number}: {amount:,.2f} x {m} months x 2% = {amount * Decimal('0.02') * m:,.4f}")
print(f"Basic tax interest, rounded once: {interest.quantize(CENTAVO, rounding=ROUND_HALF_UP):,.2f}")
