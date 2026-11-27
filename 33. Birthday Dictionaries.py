# Exercise: Birthday Dictionaries (Practice Python)
# Part 1 of the Birthday series.
#
# Goal:
#   Store the birthdays of some people you know (or famous people) in a
#   dictionary, with the name as the key and the birthday as the value:
#
#       birthdays = {
#           "Albert Einstein": "03/14/1879",
#           "Ada Lovelace": "12/10/1815",
#       }
#
# How it works:
#   1. Print the names of everyone in the dictionary.
#   2. Ask the user whose birthday they want to look up.
#   3. Print that person's birthday.
#
# Rule:
#   If the name isn't in the dictionary, say so instead of crashing.


birthdays = {
    "Albert Einstein": "03/14/1879",
    "Ada Lovelace": "12/10/1815",
    "Isaac Newton": "01/04/1643",
    "Marie Curie": "11/07/1867",
    "Alan Turing": "06/23/1912",
}


def find_name(name, birthdays):
    # Match names no matter how they're capitalised ("ada lovelace" works too).
    for person in birthdays:
        if person.lower() == name.lower():
            return person
    return None


print("Welcome to the birthday dictionary. We know the birthdays of:")
for name in birthdays:
    print(f"  {name}")

name = input("\nWho's birthday do you want to look up? ").strip()
person = find_name(name, birthdays)

if person:
    print(f"{person}'s birthday is {birthdays[person]}.")
else:
    print(f"Sorry, I don't know {name}'s birthday.")
