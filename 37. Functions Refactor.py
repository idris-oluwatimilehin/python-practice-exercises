# Exercise: Functions Refactor (Practice Python)
#
# Goal:
#   Pick one of your earlier exercises that is one long block of code
#   (for example 09. Guessing Game One, 18. Cows And Bulls, or 29. Tic Tac Toe Game)
#   and rewrite it here using functions.
#
# Rules:
#   - Each function should do ONE job (e.g. get_input(), check_guess(), draw_board()).
#   - Pass values in as arguments and send results back with return,
#     instead of relying on global variables.
#   - Put the main program in a main() function and call it with:
#
#       if __name__ == "__main__":
#           main()
#
#   The program should behave exactly the same as before.


# Refactored: 09. Guessing Game One
# The original was one block of code. Here each job is its own function.
# get_guess() also checks the number is in range, which the original didn't.

import random


def pick_number(low=1, high=9):
    return random.randint(low, high)


def get_guess(low, high):
    while True:
        try:
            guess = int(input(f"Guess the number ({low}-{high}): "))
        except ValueError:
            print("That's not a number.")
            continue
        if low <= guess <= high:
            return guess
        print(f"Please pick a number from {low} to {high}.")


def check_guess(guess, number):
    # Returns "too low", "too high" or "correct".
    if guess < number:
        return "too low"
    elif guess > number:
        return "too high"
    return "correct"


def play(low=1, high=9):
    number = pick_number(low, high)
    guesses = 0

    while True:
        guess = get_guess(low, high)
        guesses += 1
        result = check_guess(guess, number)

        if result == "correct":
            print(f"Correct! It took you {guesses} guesses.")
            return guesses
        print(result)


def main():
    play()


if __name__ == "__main__":
    main()
