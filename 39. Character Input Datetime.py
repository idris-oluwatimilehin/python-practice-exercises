# Exercise: Character Input Datetime (Practice Python)
#
# Goal:
#   Go back to exercise 1 (Character Input): ask for the user's name and age,
#   and tell them the year they will turn 100.
#
# The change:
#   In exercise 1 you probably typed the current year into the code.
#   This time, get the current year from the datetime module, so the program
#   is still correct next year.
#
# Hints:
#   - import datetime
#   - datetime.date.today().year   gives the current year as a number.


import datetime

current_year = datetime.date.today().year   # no more typing the year in

name = input("What is your name? ").strip()

while True:
    try:
        age = int(input("What is your age? "))
    except ValueError:
        print("Please type your age as a number.")
        continue
    if age < 0:
        print("Age can't be negative.")
        continue
    break

year_turn_100 = current_year - age + 100

if age >= 100:
    print(f"{name}, you already turned 100 in {year_turn_100}!")
else:
    print(f"{name}, you will be 100 years old in {year_turn_100}.")
