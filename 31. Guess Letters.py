# Exercise: Guess Letters (Practice Python)
# Part 2 of the Hangman series.
#
# Goal:
#   Let the user guess the letters of a secret word, one at a time.
#   For now, just use a fixed word, e.g. "EVAPORATE".
#
# How it works:
#   1. Show the word as dashes, one per letter:  _ _ _ _ _ _ _ _ _
#   2. Ask the user to guess a letter.
#   3. If the letter is in the word, reveal it everywhere it appears:
#        guess "E"  ->  E _ _ _ _ _ _ _ E
#   4. Repeat until the whole word is revealed.
#
# Rules:
#   - Treat lowercase and uppercase guesses the same.
#   - If the user guesses a letter they already guessed, tell them and
#     don't count it again.


def show_word(word, guessed):
    # Show guessed letters, and a dash for each letter not guessed yet.
    return " ".join(letter if letter in guessed else "_" for letter in word)


word = "EVAPORATE"
guessed = set()   # a set ignores duplicates, handy for "already guessed"
guesses = 0

print("Welcome to Guess Letters!")
print(show_word(word, guessed))

while not all(letter in guessed for letter in word):
    guess = input("Guess a letter: ").strip().upper()

    if len(guess) != 1 or not guess.isalpha():
        print("Please type a single letter.")
        continue

    if guess in guessed:
        print(f"You already guessed {guess}.")
        continue

    guessed.add(guess)
    guesses += 1

    if guess in word:
        print("Yes!")
    else:
        print(f"Sorry, {guess} isn't in the word.")

    print(show_word(word, guessed))

print(f"You got it! The word was {word}. It took you {guesses} guesses.")
