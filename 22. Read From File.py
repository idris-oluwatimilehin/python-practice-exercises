# Exercise: Read From File (Practice Python)
#
# Read a text file of names (nameslist.txt) and count how many times
# each name appears.


with open("nameslist.txt",  "r", encoding="utf-8") as file:
    context = file.readlines()


counts = {}
for word in context:
    name = word.strip()
    if name in counts :
        counts[name] += 1
    else:
        counts[name] = 1
for name, count in counts.items():
    print(f"{name} : {count}")
