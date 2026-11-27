# Exercise: Hangman (Practice Python)
# Part 3 (the final part) of the Hangman series.
#
# Goal:
#   Combine exercise 30 (Pick Word) and exercise 31 (Guess Letters) into a
#   full game of Hangman.
#
# How it works:
#   1. Pick a random word from the word file.
#   2. The player guesses letters, like in exercise 31.
#   3. Only count WRONG guesses. The player loses after 6 wrong guesses.
#   4. After each guess, show the word so far and how many guesses are left.
#   5. When the game ends, say whether they won or lost, and show the word.
#
# Bonus:
#   - Ask if they want to play again.
#   - Draw the hangman with print statements as the wrong guesses add up.


import random

MAX_WRONG = 6

# One picture for each number of wrong guesses (0 to 6).
# The r before each string means "raw": backslashes are shown as-is.
HANGMAN = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]


def pick_word(filename="words.txt"):
    # From exercise 30.
    with open(filename, "r") as file:
        words = [line.strip().upper() for line in file if line.strip()]
    return random.choice(words)


def show_word(word, guessed):
    # From exercise 31.
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_game():
    word = pick_word()
    guessed = set()
    wrong = 0

    print("\nWelcome to Hangman!")

    while wrong < MAX_WRONG:
        print(HANGMAN[wrong])
        print(show_word(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        guess = input("Guess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please type a single letter.")
            continue

        if guess in guessed:
            print(f"You already guessed {guess}.")
            continue

        guessed.add(guess)

        if guess in word:
            print("Yes!")
            if all(letter in guessed for letter in word):
                print(show_word(word, guessed))
                print(f"You win! The word was {word}.")
                return
        else:
            print(f"Sorry, {guess} isn't in the word.")
            wrong += 1   # only wrong guesses count

    print(HANGMAN[wrong])
    print(f"You lose! The word was {word}.")


def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
