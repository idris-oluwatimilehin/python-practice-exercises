# Exercise: List Ends (Practice Python)
#
# Write a function that takes a list and returns a new list with only
# its first and last items.


def lil(x):
    y = [x[0], x[-1]]
    return y

a = [5, 10, 15, 20, 25]


b = lil(a)

print(b)
