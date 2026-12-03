"""Lesson 12, step 1: why you cannot just divide by four and round."""

from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")
yearly_basic = Decimal("3938.14")

quarter = (yearly_basic / 4).quantize(CENTAVO, rounding=ROUND_HALF_UP)
print("One quarter:", quarter)
print("Four quarters add up to:", quarter * 4)
print("The year's tax is:      ", yearly_basic)
print("Difference:             ", quarter * 4 - yearly_basic)
