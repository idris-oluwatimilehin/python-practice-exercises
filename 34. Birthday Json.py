# Exercise: Birthday Json (Practice Python)
# Part 2 of the Birthday series.
#
# Goal:
#   Take your birthday dictionary from exercise 33 and save it to a JSON file
#   (e.g. birthdays.json), so the data is kept between runs of the program.
#
# How it works:
#   1. Load the birthdays from the JSON file when the program starts.
#   2. Let the user look up a birthday, like in exercise 33.
#   3. Let the user ADD a new person and birthday.
#   4. Save the updated dictionary back to the JSON file.
#
# Hints:
#   - import json
#   - json.load(file) reads a file into a dictionary.
#   - json.dump(dictionary, file) writes a dictionary into a file.


import json

FILENAME = "birthdays.json"

# Used the first time, before birthdays.json exists.
DEFAULT_BIRTHDAYS = {
    "Albert Einstein": "03/14/1879",
    "Ada Lovelace": "12/10/1815",
    "Isaac Newton": "01/04/1643",
    "Marie Curie": "11/07/1867",
    "Alan Turing": "06/23/1912",
}


def load_birthdays():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return dict(DEFAULT_BIRTHDAYS)


def save_birthdays(birthdays):
    with open(FILENAME, "w") as file:
        json.dump(birthdays, file, indent=4)


def find_name(name, birthdays):
    for person in birthdays:
        if person.lower() == name.lower():
            return person
    return None


def look_up(birthdays):
    name = input("Who's birthday do you want to look up? ").strip()
    person = find_name(name, birthdays)
    if person:
        print(f"{person}'s birthday is {birthdays[person]}.")
    else:
        print(f"Sorry, I don't know {name}'s birthday.")


def add_person(birthdays):
    name = input("Name: ").strip()
    if not name:
        print("The name can't be empty.")
        return
    date = input("Birthday (MM/DD/YYYY): ").strip()
    birthdays[name] = date
    save_birthdays(birthdays)
    print(f"Saved {name}'s birthday.")


def main():
    birthdays = load_birthdays()
    save_birthdays(birthdays)   # makes sure the file exists after the first run

    while True:
        print("\n1) List everyone\n2) Look up a birthday\n3) Add a birthday\n4) Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            for name in birthdays:
                print(f"  {name}")
        elif choice == "2":
            look_up(birthdays)
        elif choice == "3":
            add_person(birthdays)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please type 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
