# Exercise: List Remove Duplicates (Practice Python)
#
# Write a function that takes a list and returns a new list with the
# duplicates removed. Done two ways: with a set, and with a loop.


def remove_duplicates_set(x):
    return list(set(x))


def remove_duplicates_loop(x):
    y = []
    for i in x:
        if i not in y:
            y.append(i)
    return y


r = [1, 1, 2, 2, 3, 4, 5, 2, 1, 3, 4, 2, 3, 4, 5]

print(remove_duplicates_set(r))
print(remove_duplicates_loop(r))
