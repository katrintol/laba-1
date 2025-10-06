import random
import string

letters = list(string.ascii_letters)
numbers = list(string.digits)
symbols = list("!#$%&()*+")

def generate_easy():
    try:
        nr_letters = int(input("How many letters would you like in your password?\n"))
        nr_symbols = int(input("How many symbols would you like?\n"))
        nr_numbers = int(input("How many numbers would you like?\n"))

        if nr_letters < 0 or nr_symbols < 0 or nr_numbers < 0:
            print("Values must be non-negative.")
            return

        password = ""
        for _ in range(nr_letters):
            password += random.choice(letters)
        for _ in range(nr_symbols):
            password += random.choice(symbols)
        for _ in range(nr_numbers):
            password += random.choice(numbers)

        print(f"Your Easy password is: {password}\n")
    except ValueError:
        print("Please enter valid numbers.")

def generate_average():
    try:
        char = string.ascii_letters + string.digits + string.punctuation
        length = int(input("Enter the password length you want: "))
        if length <= 0:
            print("Length must be greater than 0.")
            return
        password = "".join(random.choice(char) for _ in range(length))
        print(f"Your Average password is: {password}\n")
    except ValueError:
        print("Please enter a valid number.")

def generate_hard():
    try:
        nr_letters = int(input("How many letters would you like in your password?\n"))
        nr_symbols = int(input("How many symbols would you like?\n"))
        nr_numbers = int(input("How many numbers would you like?\n"))

        if nr_letters < 0 or nr_symbols < 0 or nr_numbers < 0:
            print("Values must be non-negative.")
            return

        password_list = []
        for _ in range(nr_letters):
            password_list.append(random.choice(letters))
        for _ in range(nr_symbols):
            password_list.append(random.choice(symbols))
        for _ in range(nr_numbers):
            password_list.append(random.choice(numbers))

        random.shuffle(password_list)
        password = "".join(password_list)
        print(f"Your Hard password is: {password}\n")
    except ValueError:
        print("Please enter valid numbers.")

def about_author():
    print("\nAuthor: Йов")
    print("Project: PyPassword Generator")
    print("Year: 2025\n")

def theory():
    print("\nTheory:")
    print("1. A secure password should include letters, numbers, and symbols.")
    print("2. The longer the password, the harder it is to crack.")
    print("3. Avoid using personal information in passwords.\n")

def main_menu():
    while True:
        print("Welcome to the PyPassword Generator!")
        print("Choose an option:")
        print("1 - Generate password")
        print("2 - Theory (Formulas)")
        print("3 - About Author")
        print("4 - Exit")

        choice = input("Enter 1-4: ")

        if choice == "1":
            sub_menu()
        elif choice == "2":
            theory()
        elif choice == "3":
            about_author()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

def sub_menu():
    while True:
        print("\nChoose difficulty level:")
        print("1 - Easy")
        print("2 - Average")
        print("3 - Hard")
        print("4 - Back to main menu")

        choice = input("Enter 1-4: ")

        if choice == "1":
            generate_easy()
        elif choice == "2":
            generate_average()
        elif choice == "3":
            generate_hard()
        elif choice == "4":
            return
        else:
            print("Invalid choice. Please enter 1-4.")

main_menu()