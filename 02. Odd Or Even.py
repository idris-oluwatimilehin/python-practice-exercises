# Exercise: Odd Or Even (Practice Python)
#
# Ask the user for a number and say whether it is odd or even.
# Extras:
#   - Give a different message if the number is a multiple of 4.
#   - Ask for a second number and say whether the first number
#     divides evenly by it.


num = int(input("Which number do you choose?: "))

if num % 4 == 0:
    print(f"{num} is a multiple of 4 (so it is even).")
elif num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")

check = int(input("Which number do you want to divide it by?: "))

if check == 0:
    print("You can't divide by zero.")
elif num % check == 0:
    print(f"{num} divides evenly by {check}.")
else:
    print(f"{num} does not divide evenly by {check}.")
