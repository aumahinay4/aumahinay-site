"""Lesson 11, answer: let the basic tax rate be chosen, so the same code works for a city.

A province may charge up to 1% basic tax; a city, up to 2% (RA 7160, Sec. 233).
The 2% below is a made-up city's rate for this exercise.
"""

from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")
SEF_RATE = Decimal("0.01")
MAX_BASIC_RATE = {"province": Decimal("0.01"), "city": Decimal("0.02")}


def to_centavo(amount):
    return amount.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def yearly_tax(av, basic_rate=Decimal("0.01"), place="province"):
    """Basic tax and SEF tax for one year, refusing a rate above the legal maximum."""
    if basic_rate > MAX_BASIC_RATE[place]:
        raise ValueError(f"a {place} cannot charge more than {MAX_BASIC_RATE[place]:.0%} basic tax")
    return to_centavo(av * basic_rate), to_centavo(av * SEF_RATE)


av = Decimal("24000")
for place, rate in [("province", Decimal("0.01")), ("city", Decimal("0.02"))]:
    basic, sef = yearly_tax(av, rate, place)
    print(f"In a {place:<8} at {rate:.0%}: basic {basic:>8,.2f} + SEF {sef:>6,.2f} = {basic + sef:>8,.2f}")

try:
    yearly_tax(av, Decimal("0.015"), "province")
except ValueError as problem:
    print("Refused:", problem)
