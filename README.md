# 40 Python Exercises

My solutions to the 40 beginner exercises from [Practice Python](https://www.practicepython.org/), written while learning Python.

The exercises start with simple input and lists, and build up to small games, web scraping, reading and writing files, JSON, and plotting. Each file starts with a short description of what the exercise asks for.

## Exercises

| # | Exercise | What it does | Topics |
|---|---|---|---|
| 01 | Character Input | Tells you the year you'll turn 100 | `input`, f-strings |
| 02 | Odd Or Even | Says if a number is odd, even, or a multiple of 4 | `%`, `if/elif/else` |
| 03 | List Less Than Ten | Splits a list into numbers below and above your choice | lists, loops, `try/except` |
| 04 | Divisors | Lists every divisor of a number | `range`, loops |
| 05 | List Overlap | Finds the numbers two lists have in common | sets, list comprehensions |
| 06 | String Lists | Checks if a word is a palindrome | string slicing |
| 07 | List Comprehension | Keeps only the even numbers of a list | list comprehensions |
| 08 | Rock Paper Scissors | Two-player Rock Paper Scissors, with replays | `while` loops, input checking |
| 09 | Guessing Game One | Guess the computer's random number from 1 to 9 | `random`, loops |
| 10 | List Overlap Comprehensions | Common numbers of two random lists | functions, list comprehensions |
| 11 | Check Primality Functions | Says if a number is prime | `for/else` |
| 12 | List Ends | Returns the first and last items of a list | functions, indexing |
| 13 | Fibonacci | Generates as many Fibonacci numbers as you ask for | functions, lists |
| 14 | List Remove Duplicates | Removes duplicates, using a set and using a loop | sets, functions |
| 15 | Reverse Word Order | Reverses the words in a sentence | `split`, `join` |
| 16 | Password Generator | Makes a weak or strong random password | `random`, `string` |
| 17 | Decode A Web Page | Prints today's New York Times headlines | `requests`, BeautifulSoup |
| 18 | Cows And Bulls | Guess a 4-digit number with cow/bull hints | `Counter`, games |
| 19 | Decode A Web Page Two | Prints the full text of an online article | web scraping, CSS selectors |
| 20 | Element Search | Searches a sorted list, including with binary search | binary search |
| 21 | Write To A File | Saves the NYT headlines to a text file | writing files |
| 22 | Read From File | Counts how often each name appears in a file | reading files, dictionaries |
| 23 | File Overlap | Finds the numbers two files have in common | reading files, sets |
| 24 | Draw A Game Board | Draws a game board of any size | nested loops |
| 25 | Guessing Game Two | The computer guesses *your* number | binary search |
| 26 | Check Tic Tac Toe | Works out who won a Tic Tac Toe board | 2D lists |
| 27 | Tic Tac Toe Draw | Two players place X and O on the board | 2D lists, input checking |
| 28 | Max Of Three | Finds the largest of three numbers without `max()` | functions, `if/elif/else` |
| 29 | Tic Tac Toe Game | The full two-player game, with scores | combining functions |
| 30 | Pick Word | Picks a random word from a file | reading files, `random` |
| 31 | Guess Letters | Guess a word one letter at a time | sets, strings |
| 32 | Hangman | Full Hangman game with drawings | combining functions |
| 33 | Birthday Dictionaries | Looks up someone's birthday | dictionaries |
| 34 | Birthday Json | Saves and loads birthdays in a JSON file | `json` |
| 35 | Birthday Months | Counts birthdays per month | `Counter` |
| 36 | Birthday Plots | Bar chart of birthdays per month | `matplotlib` |
| 37 | Functions Refactor | Exercise 09 rewritten with functions | refactoring |
| 38 | f Strings | Examples of f-string formatting | f-strings |
| 39 | Character Input Datetime | Exercise 01, using the real current year | `datetime` |
| 40 | Error Checking | A reusable function for safe number input | `try/except` |

## Running the exercises

You need Python 3. Each exercise is a single file. To run one, open a terminal in this folder and run, for example:

```
python "29. Tic Tac Toe Game.py"
```

Most exercises only use Python's built-in modules. A few need extra libraries, which you can install with:

```
python -m pip install -r requirements.txt
```

## Notes

- **17, 19 and 21** download web pages, so they need an internet connection.
- **22, 23, 30 and 32** read the `.txt` files in this folder, so run them from this folder.
- **34** creates `birthdays.json`. Run it before **35** and **36**, which read that file.

## Credits

The exercises come from [practicepython.org](https://www.practicepython.org/) by Michele Pratusevich. The descriptions at the top of each file are short summaries, not the original text.
