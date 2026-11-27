# Exercise: List Comprehension (Practice Python)
#
# Use a single line of Python (a list comprehension) to make a new list
# containing only the even numbers of a given list.


a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
b = [value for value in a if value %2 == 0 ]
print(b)
