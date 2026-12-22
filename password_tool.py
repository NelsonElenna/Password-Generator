# Password Generator and Strength Checker

import secrets  # safer than "random" for passwords
import string


def generate_password():
    try:
        length = int(input("Password length (12 to 64): "))
    except ValueError:
        print("Please type a whole number.")
        return

    if length < 12 or length > 64:
        print("Choose a length from 12 to 64.")
        return

    characters = string.ascii_letters + string.digits + string.punctuation

    # keep making passwords until one has all four kinds of character
    while True:
        password = ""
        for i in range(length):
            password = password + secrets.choice(characters)

        if count_types(password) == 4:
            break

    print("Your password:", password)


def count_types(password):
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for letter in password:
        if letter.islower():
            has_lower = True
        elif letter.isupper():
            has_upper = True
        elif letter.isdigit():
            has_digit = True
        else:
            has_symbol = True

    # True counts as 1 and False counts as 0
    return has_lower + has_upper + has_digit + has_symbol


def check_password():
    password = input("Type a sample password (not a real one): ")

    # a few very common passwords that are never safe
    common = ["password", "password123", "123456", "12345678", "qwerty"]

    if password.lower() in common or len(password) < 8:
        print("Strength: Weak")
    elif len(password) >= 12 and count_types(password) >= 3:
        print("Strength: Strong")
    else:
        print("Strength: Medium")

    print("Tip: longer passwords that you don't reuse are best.")


while True:
    print("\n1. Generate a password")
    print("2. Check a password")
    print("3. Quit")
    choice = input("Choose 1-3: ")

    if choice == "1":
        generate_password()
    elif choice == "2":
        check_password()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Invalid choice, try again.")
