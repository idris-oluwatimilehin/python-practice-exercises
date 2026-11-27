# Exercise: Max Of Three (Practice Python)
#
# Goal:
#   Write a function that takes three numbers as arguments and returns the
#   largest of them.
#
# Rule:
#   Do NOT use Python's built-in max() function. Use if / elif / else.
#
# Example:
#   max_of_three(3, 9, 5)   -> 9
#   max_of_three(-1, -7, -3) -> -1


def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c   # if it isn't a or b, it has to be c


print(max_of_three(3, 9, 5))      # 9
print(max_of_three(-1, -7, -3))   # -1
print(max_of_three(4, 4, 2))      # 4 (works when numbers are equal)
print(max_of_three(1.5, 2.5, 2))  # 2.5 (works with decimals too)


