# Exercise: Character Input (Practice Python)
#
# Ask the user for their name and age, then tell them the year
# they will turn 100 years old.


user_name = input("What is your name?: ")
user_age = int(input("What is your age?: "))
current_year = int(input("What is the current year?: "))

year_turn_100 = current_year - user_age + 100
print(f"{user_name}, you will be 100 years old in {year_turn_100}.")
