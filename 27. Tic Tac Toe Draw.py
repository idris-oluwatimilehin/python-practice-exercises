# Exercise: Tic Tac Toe Draw (Practice Python)
# Part 3 of the Tic Tac Toe series (Part 1 = Draw A Game Board, Part 2 = Check Tic Tac Toe).
#
# Goal:
#   Keep the board as a 3x3 list of lists, where 0 = empty, 1 = player 1 (X),
#   2 = player 2 (O):
#
#       game = [[0, 0, 0],
#               [0, 0, 0],
#               [0, 0, 0]]
#
#   Ask the players for moves as "row,col" (e.g. "1,3" means row 1, column 3),
#   alternating between player 1 and player 2. After each move, put the
#   player's number into the board and print the board again.
#
# Rules:
#   - Don't allow a move onto a square that is already taken.
#   - Rows and columns are numbered 1 to 3 for the user (remember lists start at 0).
#
# Bonus:
#   Print the board using X and O instead of 1 and 2, reusing your board
#   drawing code from exercise 24.


game = [[0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]]

SYMBOLS = {0: " ", 1: "X", 2: "O"}   # what to show for each number


def print_board(board):
    # Same grid as exercise 24, but with X / O inside the squares.
    for row in board:
        print(" --- --- ---")
        for square in row:
            print(f"| {SYMBOLS[square]} ", end="")
        print("|")
    print(" --- --- ---")


def get_move(board, player):
    # Keep asking until the player gives a valid, empty square.
    while True:
        move = input(f"Player {player} ({SYMBOLS[player]}), enter your move as row,col: ")
        parts = move.split(",")

        if len(parts) != 2:
            print("Please type two numbers separated by a comma, like 1,3.")
            continue

        try:
            row = int(parts[0]) - 1   # user types 1-3, lists use 0-2
            col = int(parts[1]) - 1
        except ValueError:
            print("Those need to be numbers, like 1,3.")
            continue

        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Rows and columns go from 1 to 3.")
            continue

        if board[row][col] != 0:
            print("That square is already taken. Pick another one.")
            continue

        return row, col


player = 1
print_board(game)

for turn in range(9):   # a board has 9 squares
    row, col = get_move(game, player)
    game[row][col] = player
    print_board(game)

    player = 2 if player == 1 else 1   # switch turns

print("The board is full!")

