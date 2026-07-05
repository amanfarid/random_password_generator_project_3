from utils import clear_screen, pause, line
from password_manager import generate_password


while True:

    clear_screen()

    line()
    print("      RANDOM PASSWORD GENERATOR")
    line()

    print("1. Generate Password")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        clear_screen()

        try:

            length = int(input("Enter password length (minimum 4): "))

            if length < 4:
                print("\nPassword length must be at least 4.")
                pause()
                continue

            option = input("Include special characters? (y/n): ").lower()

            use_special = option == "y"

            password = generate_password(length, use_special)

            clear_screen()

            print("Password Generated Successfully!\n")
            print(f"Your Password: {password}")

        except ValueError:
            print("\nPlease enter a valid number.")

        pause()

    elif choice == "2":

        clear_screen()

        print("Thank you for using Password Generator.")
        break

    else:

        print("\nInvalid choice.")
        pause()