# Exercise: Guessing Game Two (Practice Python)
#
# Goal:
#   This is the reverse of Guessing Game One. Instead of the computer
#   picking a number for the user to guess, YOU think of a number between
#   0 and 100 and the PROGRAM tries to guess it.
#
# How it works:
#   1. Think of a number between 0 and 100 and keep it in your head.
#   2. The program makes a guess.
#   3. You tell it whether the guess is:
#        - too high
#        - too low
#        - correct (your number)
#   4. The program adjusts its next guess based on your answer and
#      repeats until it gets your number.
#
# Output:
#   When the number is found, print how many guesses it took.
#
# Strategy (the part you have to decide):
#   - Naive:   start at 1 and count up (2, 3, 4, ...) until you hit it.
#              This works but is slow, up to 100 guesses.
#   - Better:  guess 50 (the middle of the range), then move up or down
#              by 1 depending on the answer.
#   - Challenge: find the OPTIMAL strategy, meaning the one that needs
#              the fewest guesses in the worst case.
#              Hint: think about what each answer ("too high" / "too low")
#              lets you rule out.


def get_answer():
    while True:
        try:
            answer = int(input("Is my guess\n1) too high,\n2) too low,\n3) correct\nchoose: "))
        except ValueError:
            print("That's not a number. Please type 1, 2 or 3.")
            continue
        if answer in (1, 2, 3):
            return answer
        print("Please type 1, 2 or 3.")


print("Think of a number between 0 and 100 and I'll try to guess it.")

low = 0
high = 100
guesses = 0

while low <= high:
    middle = (low + high) // 2
    guesses += 1
    print(f"\nI guess {middle}.")
    answer = get_answer()

    if answer == 3:
        print(f"I got it! Your number is {middle}. It took me {guesses} guesses.")
        break
    elif answer == 2:        # too low, so your number is bigger
        low = middle + 1
    else:                    # too high, so your number is smaller
        high = middle - 1
else:
    print("Hmm, that's not possible. Did you give me a wrong answer somewhere?")
