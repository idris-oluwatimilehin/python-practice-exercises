# Exercise: Birthday Months (Practice Python)
# Part 3 of the Birthday series.
#
# Goal:
#   Load the birthdays from your JSON file (exercise 34) and count how many
#   people have a birthday in each month.
#
# Example output:
#   {"May": 3, "November": 2, "December": 1}
#
# Hints:
#   - Get the month out of each date string (e.g. "03/14/1879" -> March).
#   - from collections import Counter  can do the counting for you.
#   - You can turn a month number into a name with a list of month names,
#     or with the datetime module.


import json
from collections import Counter

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def load_birthdays(filename="birthdays.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"{filename} not found. Run exercise 34 first to create it.")
        return {}


def count_months(birthdays):
    # "03/14/1879" -> split on "/" -> "03" -> 3 -> MONTHS[2] -> "March"
    months = [MONTHS[int(date.split("/")[0]) - 1] for date in birthdays.values()]
    return Counter(months)


if __name__ == "__main__":
    birthdays = load_birthdays()
    counts = count_months(birthdays)

    print(dict(counts))
    print()
    for month in MONTHS:   # print in calendar order
        if month in counts:
            print(f"{month:<10} {counts[month]}")
