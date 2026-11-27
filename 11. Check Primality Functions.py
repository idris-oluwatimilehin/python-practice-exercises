# Exercise: Check Primality Functions (Practice Python)
#
# Ask the user for a number and say whether it is prime
# (only divisible by 1 and itself).


while True:
    User_Input = int(input("Which number do you want to check?: "))

    if User_Input < 2 :
        print("not prime")
        continue
    for i in range(2,User_Input ):
        if User_Input %i == 0:
            print("not prime")
            break
    else :
        print("prime")
        break
