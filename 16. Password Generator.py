# Exercise: Password Generator (Practice Python)
#
# Generate a password for the user. A weak password joins two random
# words; a strong one mixes lowercase, uppercase, digits and symbols.


import random
import string


def weak_password_generator():
    words = ['cow', 'queue', 'banana', 'airport', 'destination']
    return random.choice(words) + random.choice(words)

def strong_password_generator(length=12):
    lower_letters = string.ascii_lowercase
    upper_letters = string.ascii_uppercase
    digits = string.digits
    special_characters = string.punctuation
    password_chars = [
    random.choice(lower_letters),
    random.choice(upper_letters),
    random.choice(digits),
    random.choice(special_characters)
]
    all_characters = lower_letters + upper_letters + digits + special_characters
    remaining_length = length - 4
    for _ in range(remaining_length):
        password_chars.append(random.choice(all_characters))


    random.shuffle(password_chars)


    return "".join(password_chars)

def main():
    print("Welcome to the password generator!")


    user_choice = input("Do you want a 'weak' or 'strong' password?: ").strip().lower()


    if user_choice == "weak":
        password = weak_password_generator()
        print("Your new password is:", password)

    elif user_choice == "strong":
        password = strong_password_generator()
        print("Your new password is:", password)

    else:
        print("Sorry, please run the program again and type 'weak' or 'strong'.")


if __name__ == "__main__":
    main()
