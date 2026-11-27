# Exercise: Birthday Plots (Practice Python)
# Part 4 (the final part) of the Birthday series.
#
# Goal:
#   Take the month counts from exercise 35 and draw them as a bar chart,
#   with months on the x-axis and the number of birthdays on the y-axis.
#
# Setup:
#   Practice Python uses the Bokeh library. matplotlib also works.
#   Install one first, e.g.:   pip install bokeh   (or  pip install matplotlib)
#
# Hints:
#   - Bokeh: from bokeh.plotting import figure, show, output_file
#   - matplotlib: import matplotlib.pyplot as plt, then plt.bar(...) and plt.show()


import json
from collections import Counter

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib is not installed. Run:  pip install matplotlib")
    raise SystemExit

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def load_birthdays(filename="birthdays.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"{filename} not found. Run exercise 34 first to create it.")
        raise SystemExit


def count_months(birthdays):
    # From exercise 35.
    months = [MONTHS[int(date.split("/")[0]) - 1] for date in birthdays.values()]
    return Counter(months)


birthdays = load_birthdays()
counts = count_months(birthdays)

# Every month in calendar order, with 0 for months nobody was born in.
values = [counts.get(month, 0) for month in MONTHS]
short_names = [month[:3] for month in MONTHS]   # "January" -> "Jan"

plt.bar(short_names, values)
plt.title("Birthdays per month")
plt.xlabel("Month")
plt.ylabel("Number of birthdays")
plt.yticks(range(0, max(values) + 2))   # whole numbers only
plt.show()
