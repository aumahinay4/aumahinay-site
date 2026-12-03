"""Lesson 12: split a year's property tax into four quarters and find which are late.

Rule used (Republic Act No. 7160, Sec. 250): the basic tax and the SEF tax may be paid
in four equal installments, due on or before March 31, June 30, September 30 and December 31.
"""

from datetime import date
from decimal import Decimal, ROUND_DOWN

CENTAVO = Decimal("0.01")


def split_in_four(yearly):
    """Four installments that add back exactly to the year's tax.

    The first three are a quarter of the tax, cut down to the centavo;
    the fourth takes whatever is left, so no centavo is lost or invented.
    """
    first = (yearly / 4).quantize(CENTAVO, rounding=ROUND_DOWN)
    return [first, first, first, yearly - 3 * first]


def due_dates(year):
    """The last day to pay each quarter without interest."""
    return [date(year, 3, 31), date(year, 6, 30), date(year, 9, 30), date(year, 12, 31)]


# Carla Lim's commercial lot from Lesson 11 (made-up owner), tax year 2027
year = 2027
basic = Decimal("3938.14")
sef = Decimal("3938.14")
paid_on = date(2027, 8, 10)

basic_parts = split_in_four(basic)
sef_parts = split_in_four(sef)

print(f"Tax year {year}, paid on {paid_on:%B %d, %Y}")
print(f"{'Quarter':<9}{'Due on':<20}{'Basic':>10}{'SEF':>10}{'Total':>10}  Status")
for number, (due, b, s) in enumerate(zip(due_dates(year), basic_parts, sef_parts), start=1):
    status = "late" if paid_on > due else "on time"
    due_text = f"{due:%B %d, %Y}"
    print(f"Q{number:<8}{due_text:<20}{b:>10,.2f}{s:>10,.2f}{b + s:>10,.2f}  {status}")
print(f"{'Year':<29}{sum(basic_parts):>10,.2f}{sum(sef_parts):>10,.2f}{sum(basic_parts) + sum(sef_parts):>10,.2f}")
