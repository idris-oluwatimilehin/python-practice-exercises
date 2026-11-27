# Exercise: List Overlap Comprehensions (Practice Python)
#
# Generate two lists of random numbers, then use a list comprehension
# to find the numbers they have in common (no duplicates).


import random


def random_values(x):
    for i in range(20):
        values = random.randint(1,100)
        x.append(values)
    return x
d = []
e = []
random_values(d)
random_values(e)

f = [ i for i in set(d) if  i in e ]
print(f)
