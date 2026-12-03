"""Lesson 13: what the owner pays for this year's tax on a given day: a discount or a penalty.

Rules used:
- RA 7160, Sec. 251: a discount of up to 20% for paying on time or ahead, set by each local
  government's ordinance. The example province gives 10% to a quarter paid on or before its due date.
- RA 7160, Sec. 255: interest of 2% a month (or part of a month) on tax paid late, at most 36 months.
  The example province's order of payment counts the months from January of the tax year,
  with the month of payment included: paid in August, a late quarter carries 8 x 2% = 16%.
- Rounding, as on that order of payment: each fund's discount is cut down to the centavo,
  and each fund's interest is rounded half up.
"""

from datetime import date
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

CENTAVO = Decimal("0.01")
DISCOUNT = Decimal("0.10")          # 10% for a quarter paid on time
INTEREST_PER_MONTH = Decimal("0.02")


def split_in_four(yearly):
    first = (yearly / 4).quantize(CENTAVO, rounding=ROUND_DOWN)
    return [first, first, first, yearly - 3 * first]


def due_dates(year):
    return [date(year, 3, 31), date(year, 6, 30), date(year, 9, 30), date(year, 12, 31)]


def months_late(paid_on):
    """Months from January of the tax year up to the month of payment, both included.

    For this year's tax that is simply the month's number: 8 for August.
    """
    return paid_on.month


def settle(yearly, year, paid_on):
    """One fund's tax for the year, paid on one day: returns (late, interest, on_time, discount, due)."""
    late = on_time = Decimal("0")
    for amount, due in zip(split_in_four(yearly), due_dates(year)):
        if paid_on > due:
            late += amount
        else:
            on_time += amount
    rate = INTEREST_PER_MONTH * months_late(paid_on) if late else Decimal("0")
    interest = (late * rate).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    discount = (on_time * DISCOUNT).quantize(CENTAVO, rounding=ROUND_DOWN)
    return late, interest, on_time, discount, late + interest + on_time - discount


# Carla Lim's commercial lot (made-up owner): basic tax and SEF tax are each 3,938.14 a year
year = 2027
basic = sef = Decimal("3938.14")

for paid_on in [date(2027, 2, 15), date(2027, 8, 10), date(2027, 12, 3)]:
    print(f"Paid on {paid_on:%B} {paid_on.day}, {paid_on.year}")
    print(f"{'':<6}{'Late':>10}{'Interest':>10}{'On time':>10}{'Discount':>10}{'Due':>10}")
    total = Decimal("0")
    for fund, yearly in [("Basic", basic), ("SEF", sef)]:
        late, interest, on_time, discount, due = settle(yearly, year, paid_on)
        total += due
        print(f"{fund:<6}{late:>10,.2f}{interest:>10,.2f}{on_time:>10,.2f}{discount:>10,.2f}{due:>10,.2f}")
    print(f"{'Total to pay':<46}{total:>10,.2f}")
    print()
