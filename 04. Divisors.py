# Exercise: Divisors (Practice Python)
#
# Ask the user for a number and print a list of all its divisors
# (every number that divides into it with no remainder).


num = int(input("Which number do you choose?: "))

divisors = []
for i in range(1, num + 1):   # + 1 so the number itself is included
    if num % i == 0:
        divisors.append(i)
print(divisors)
