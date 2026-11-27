# Exercise: Error Checking (Practice Python)
#
# Goal:
#   Make a program that asks the user for input and does NOT crash when they
#   type something wrong.
#
# How it works:
#   1. Ask the user for a whole number (e.g. their age).
#   2. If they type something that isn't a number, catch the error with
#      try / except ValueError, tell them, and ask again.
#   3. If it's a number but makes no sense (e.g. a negative age), ask again.
#   4. Once the input is valid, print it back to them.
#
# Bonus:
#   Go back to one of your older exercises (e.g. 09. Guessing Game One or
#   08. Rock Paper Scissors) and add error checking to its inputs.


def get_int(prompt, low=None, high=None):
    # Keep asking until the user types a whole number in the allowed range.
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print(f"'{text}' is not a whole number. Please try again.")
            continue

        if low is not None and number < low:
            print(f"The number must be at least {low}.")
            continue
        if high is not None and number > high:
            print(f"The number must be at most {high}.")
            continue

        return number


age = get_int("How old are you? ", low=0, high=130)
print(f"Thanks! You are {age} years old.")

# The same function works for any number question:
favourite = get_int("Pick a number from 1 to 10: ", low=1, high=10)
print(f"You picked {favourite}.")
