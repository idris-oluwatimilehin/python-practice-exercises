# Exercise: Check Tic Tac Toe (Practice Python)
# Part 2 of the Tic Tac Toe series (Part 1 = 24. Draw A Game Board).
#
# Goal:
#   Given a Tic Tac Toe board, work out whether someone has won.
#
# The board:
#   Store it as a 3x3 list of lists, where 0 = empty, 1 = player 1,
#   2 = player 2. For example:
#
#       winner_is_2 = [[2, 2, 0],
#                      [2, 1, 0],
#                      [2, 1, 1]]
#
#       winner_is_1 = [[1, 2, 0],
#                      [2, 1, 0],
#                      [2, 1, 1]]
#
#       no_winner   = [[1, 2, 0],
#                      [2, 1, 0],
#                      [2, 1, 2]]
#
# How it works:
#   Write a function that takes a board and checks every way to win:
#     - each of the 3 rows
#     - each of the 3 columns
#     - the 2 diagonals
#   A line is a win if all 3 squares hold the same player's number (not 0).
#
# Output:
#   Return (or print) 1 if player 1 won, 2 if player 2 won,
#   and 0 if nobody has won yet.
#
# Hint:
#   Test your function with the three example boards above.


def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != 0:
            return row[0]      # this is the winning player's number
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != 0:
            return board[0][col] 
    
    if board[0][0] == board[1][1] == board[2][2] and board[1][1] != 0:
            return board[1][1]
    if board[0][2] == board[1][1] == board[2][0] and board[1][1] != 0:
            return board[1][1]
    return 0                  # nobody won

winner_is_2 = [[2, 2, 0],
               [2, 1, 0],
               [2, 1, 1]]

winner_is_1 = [[1, 2, 0],
               [2, 1, 0],
               [2, 1, 1]]

no_winner = [[1, 2, 0],
             [2, 1, 0],
             [2, 1, 2]]

def announce_winner(board):
    winner = check_winner(board)
    if winner == 0:
        print("Nobody has won yet.")
    else:
        print(f"Player {winner} won!")


announce_winner(winner_is_2)   
announce_winner(winner_is_1)   
announce_winner(no_winner)     