# Exercise: f Strings (Practice Python)
#
# Goal:
#   Practice formatting output with f-strings.
#
# How it works:
#   1. Ask the user for their name and the year they were born.
#   2. Print a sentence that uses both values, e.g.:
#        "Hello Ada, you will turn 30 in 2026."
#      using an f-string:  f"Hello {name}, ..."
#
# Extra practice:
#   - Put a calculation inside the braces:  f"{2026 - birth_year}"
#   - Format a decimal to 2 places:          f"{price:.2f}"
#   - Line up text in columns:               f"{name:<10}|{age:>5}"


import datetime

current_year = datetime.date.today().year

name = input("What is your name? ").strip()

while True:
    try:
        birth_year = int(input("What year were you born? "))
        break
    except ValueError:
        print("Please type a year, like 2005.")

# Basic f-string: put variables straight into the text.
print(f"Hello {name}, you will turn {current_year - birth_year} in {current_year}.")

# A calculation inside the braces.
print(f"You will turn 100 in {birth_year + 100}.")

# Decimal places: .2f means 2 digits after the point.
days_old = (current_year - birth_year) * 365.25
print(f"That's roughly {days_old:.2f} days, or {days_old:,.0f} with commas.")

# Lining up columns: < left-aligns, > right-aligns, the number is the width.
print()
print(f"{'Name':<10}|{'Born':>6}|{'Age':>5}")
print(f"{name:<10}|{birth_year:>6}|{current_year - birth_year:>5}")
