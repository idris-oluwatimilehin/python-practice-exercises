# Exercise: File Overlap (Practice Python)
#
# Read two files of numbers (happynumbers.txt and primenumbers.txt) and
# print the numbers that appear in both.


with open("happynumbers.txt", "r") as file:
    context = [int(line.strip()) for line in file.readlines() if line.strip()]


with open("primenumbers.txt", "r") as files:
    context_1 = [int(line.strip()) for line in files.readlines() if line.strip()]


c = [i for i in set(context_1) if i in context]
c.sort()
print(c)
