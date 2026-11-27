# Exercise: String Lists (Practice Python)
#
# Ask the user for a word and say whether it is a palindrome
# (reads the same forwards and backwards, like "racecar").


string = input("Which word do you choose?: ")

if string == string[::-1]:
    print("It's a palindrome.")
else:
    print("It's not a palindrome.")
