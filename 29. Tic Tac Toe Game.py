# Exercise: Tic Tac Toe Game (Practice Python)
# Part 4 (the final part) of the Tic Tac Toe series.
#
# Goal:
#   Combine the previous three parts into a full two-player game:
#     - exercise 24: drawing the board
#     - exercise 26: checking whether someone has won
#     - exercise 27: asking for moves and placing them on the board
#
# How it works:
#   1. Show the empty board.
#   2. Players take turns entering a move ("row,col").
#   3. After every move, draw the board and check for a winner.
#   4. Stop when someone wins (announce who) or the board is full (a draw).
#
# Bonus:
#   Ask if the players want to play again, and keep a score across games.


SYMBOLS = {0: " ", 1: "X", 2: "O"}


def new_board():
    return [[0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]]


def print_board(board):
    # Grid from exercise 24, with X / O in the squares (exercise 27).
    for row in board:
        print(" --- --- ---")
        for square in row:
            print(f"| {SYMBOLS[square]} ", end="")
        print("|")
    print(" --- --- ---")


def get_move(board, player):
    # From exercise 27: keep asking until we get a valid, empty square.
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


def check_winner(board):
    # From exercise 26: returns 1 or 2 for the winner, 0 if nobody has won.
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != 0:
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != 0:
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] and board[1][1] != 0:
        return board[1][1]
    if board[0][2] == board[1][1] == board[2][0] and board[1][1] != 0:
        return board[1][1]
    return 0


def play_game():
    # Plays one game. Returns the winner (1 or 2), or 0 for a draw.
    board = new_board()
    player = 1
    print_board(board)

    for turn in range(9):
        row, col = get_move(board, player)
        board[row][col] = player
        print_board(board)

        winner = check_winner(board)
        if winner != 0:
            print(f"Player {winner} ({SYMBOLS[winner]}) wins!")
            return winner

        player = 2 if player == 1 else 1

    print("The board is full. It's a draw!")
    return 0


def main():
    scores = {1: 0, 2: 0, "draws": 0}

    while True:
        result = play_game()
        if result == 0:
            scores["draws"] += 1
        else:
            scores[result] += 1

        print(f"Score -> Player 1: {scores[1]} | Player 2: {scores[2]} | Draws: {scores['draws']}")

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
