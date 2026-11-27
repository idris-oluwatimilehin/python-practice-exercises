# Exercise: Draw A Game Board (Practice Python)
#
# Part 1 of the Tic Tac Toe series.
# Ask the user what size board they want, and draw a grid of that size:
#
#    --- --- ---
#   |   |   |   |
#    --- --- ---
#   |   |   |   |
#    --- --- ---
#   |   |   |   |
#    --- --- ---


def print_border(size):
    for i in range(size):
        print(" ", end="---")
    print()


size = int(input("What size board? "))

count = 0
while size > count:
    print_border(size)
    for i in range(size):
        print("|", end="   ")
    print("|")

    count += 1
print_border(size)
