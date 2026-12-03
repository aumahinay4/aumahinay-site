"""Lesson 11: a reusable one-year property tax calculator for land.

Rules used (Republic Act No. 7160, the Local Government Code of the Philippines):
- Sec. 199: assessed value = fair market value x assessment level
- Sec. 218: each province or city sets its own assessment levels, up to a maximum
- Sec. 233: basic tax, up to 1% of assessed value in a province
- Sec. 235: Special Education Fund (SEF) tax, 1% of assessed value
"""

from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")
BASIC_RATE = Decimal("0.01")   # 1%
SEF_RATE = Decimal("0.01")     # 1%

# Assessment levels for land, in percent. These are an example province's; yours may differ.
LAND_LEVELS = {
    "Residential": 5,
    "Agricultural": 15,
    "Commercial": 17,
    "Industrial": 30,
}


def to_centavo(amount):
    """Round a peso amount to two decimal places, halves going up."""
    return amount.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def assessed_value(market_value, land_class):
    """Market value times the assessment level for this class of land."""
    level = Decimal(LAND_LEVELS[land_class]) / 100
    return to_centavo(market_value * level)


def yearly_tax(av):
    """Return the basic tax and the SEF tax for one year, as a pair."""
    basic = to_centavo(av * BASIC_RATE)
    sef = to_centavo(av * SEF_RATE)
    return basic, sef


# Three made-up properties: (owner, class of land, market value)
properties = [
    ("Ana Reyes", "Residential", Decimal("480000")),
    ("Ben Cruz", "Agricultural", Decimal("1250000")),
    ("Carla Lim", "Commercial", Decimal("2316550")),
]

print(f"{'Owner':<12}{'Class':<14}{'Market value':>14}{'Assessed':>12}{'Basic':>10}{'SEF':>10}{'Total':>11}")
for owner, land_class, mv in properties:
    av = assessed_value(mv, land_class)
    basic, sef = yearly_tax(av)
    print(f"{owner:<12}{land_class:<14}{mv:>14,.2f}{av:>12,.2f}{basic:>10,.2f}{sef:>10,.2f}{basic + sef:>11,.2f}")
