# Exercise: Guessing Game One (Practice Python)
#
# The computer picks a random number from 1 to 9. The user guesses it,
# and is told after each guess if it was too low, too high, or correct.


import random

random_number = random.randint(1, 9)

while True:
    try:
        user_input = int(input("Guess the number (1-9): "))
    except ValueError:
        print("That's not a number. Please try again.")
        continue

    if user_input < random_number:
        print("Too low")
    elif user_input > random_number:
        print("Too high")
    else:
        print("Correct!")
        break
