# Exercise: List Less Than Ten (Practice Python)
#
# Take a list of numbers and print the ones that are smaller than a
# number the user chooses (and, separately, the ones that are not).


a  = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
a3 = []
a4 = []
while True:
    try:
        user_input =  int(input("Which number do you choose?: "))
        break
    except ValueError:
        print("Please enter a valid number.")

for i in a:
    if i < user_input:
        a3.append(i)
    else:
        a4.append(i)
print(a3)
print(a4)
