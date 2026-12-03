"""Lesson 12, answer: how many days late is each quarter?"""

from datetime import date


def due_dates(year):
    return [date(year, 3, 31), date(year, 6, 30), date(year, 9, 30), date(year, 12, 31)]


paid_on = date(2027, 8, 10)
for number, due in enumerate(due_dates(2027), start=1):
    days = (paid_on - due).days      # subtracting two dates gives a timedelta; .days is a whole number
    if days > 0:
        print(f"Q{number}: {days} days late")
    else:
        print(f"Q{number}: not late, {-days} days to spare")
