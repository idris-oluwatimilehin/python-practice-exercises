# Exercise: Fibonacci (Practice Python)
#
# Ask the user how many Fibonacci numbers they want, then generate them
# with a function. Each number is the sum of the two before it:
# 1, 1, 2, 3, 5, 8, 13, ...


fib_num = int(input("How many Fibonacci numbers do you want?: "))
def fib_seq(fib_num):

    x = [1,1]
    if fib_num == 1 :
        x = [1]
        return x

    elif fib_num == 0 :
        x = []
        return x

    while len(x) < fib_num:
        x.append(x[-2] + x[-1])
    return x
b = fib_seq(fib_num)
print(b)
