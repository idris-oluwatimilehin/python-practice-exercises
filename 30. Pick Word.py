# Exercise: Pick Word (Practice Python)
# Part 1 of the Hangman series.
#
# Goal:
#   Write a function that picks a random word from a list of words in a file
#   and returns it.
#
# Setup:
#   Use a text file with one word per line. Practice Python uses the
#   SOWPODS dictionary (sowpods.txt), but any word list will do. You can make
#   your own words.txt in this folder.
#
# Hints:
#   - Read the file the same way you did in exercise 22 (Read From File).
#   - Strip the newline off each word.
#   - The random module has a function that picks a random item from a list.


import random


def pick_word(filename="words.txt"):
    # Read every non-empty line, strip the newline, and pick one at random.
    with open(filename, "r") as file:
        words = [line.strip().upper() for line in file if line.strip()]
    return random.choice(words)


if __name__ == "__main__":
    print(pick_word())
