# Exercise: List Overlap (Practice Python)
#
# Given two lists, make a new list of the numbers that appear in both,
# without duplicates.


a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

c = [i for i in set(a) if i in b]
print(c)
