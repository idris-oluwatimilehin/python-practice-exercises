# Exercise: Cows And Bulls (Practice Python)
#
# The computer picks a random 4-digit number and the user tries to guess it.
# After each guess the user is told how many digits are:
#   - cows:  the right digit in the right place
#   - bulls: the right digit in the wrong place
# The game ends when all 4 digits are right, and shows the number of guesses.


import random
from collections import Counter

print("Welcome to the Cows and Bulls game.\nFor every digit you guess correctly in the correct place, you get a cow.\nFor every digit you guessed correctly in the wrong place, you get a bull.")
no_of_guesses = 0
random_number = random.randint(1000, 9999)
list_randnum = [int(digit) for digit in str(random_number)]

while True:
    while True:
        user_input = input("Choose a 4-digit number: ")

        if user_input.isdigit() and len(user_input) == 4:
            break
        else:
            print("Invalid input. Please enter a valid 4-digit number.")

    # Build the list from the string so leading zeros (e.g. "0123") are kept
    list_num = [int(digit) for digit in user_input]

    # Cows: right digit in the right place
    no_of_cows = sum(s == g for s, g in zip(list_randnum, list_num))

    # Bulls: right digit in the wrong place, counting only digits not already used as cows
    rest_secret = Counter(s for s, g in zip(list_randnum, list_num) if s != g)
    rest_guess = Counter(g for s, g in zip(list_randnum, list_num) if s != g)
    no_of_bulls = sum((rest_secret & rest_guess).values())

    print(f"{no_of_cows} cows, {no_of_bulls} bulls ")
    no_of_guesses += 1
    if no_of_cows == 4:
        break

print(f"You completed it in {no_of_guesses} guesses")
