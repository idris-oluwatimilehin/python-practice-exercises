# Exercise: Element Search (Practice Python)
#
# Write a function that takes a sorted list of numbers and another number,
# and returns True if the number is in the list, False if not.
# Done two ways: with Python's 'in', and with a binary search.


l = [1, 2, 3, 4, 5, 6, 7]
a = 2


def test_number(number, ordered_list):
    return number in ordered_list


print(test_number(a, l))   # True
print(test_number(9, l))   # False


#  using binary search
def binary_search(number, ordered_list):
    low = 0
    high = len(ordered_list) - 1
    while low <= high:
        middle = (low + high) // 2
        if ordered_list[middle] == number:
            return True
        elif ordered_list[middle] < number:
            low = middle + 1
        else:
            high = middle - 1
    return False


print(binary_search(a, l))
print(binary_search(9, l))
