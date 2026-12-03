"""Lesson 11, step 1: one year's property tax, worked out the way you would on paper."""

from decimal import Decimal

market_value = Decimal("480000")       # what the land would sell for, set by the assessor
assessment_level = Decimal("0.05")     # 5% for residential land in our example province

assessed_value = market_value * assessment_level
basic_tax = assessed_value * Decimal("0.01")   # basic tax: 1% of the assessed value
sef_tax = assessed_value * Decimal("0.01")     # Special Education Fund: another 1%

print("Assessed value:", assessed_value)
print("Basic tax:     ", basic_tax)
print("SEF tax:       ", sef_tax)
print("Total for 2027:", basic_tax + sef_tax)
