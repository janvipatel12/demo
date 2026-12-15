
import random
import string


def random_menu():
    while True:
        print("\nRANDOM DATA GENERATION")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        ch = input("Enter your choice: ")

        if ch == "1":
            a = int(input("Enter minimum number: "))
            b = int(input("Enter maximum number: "))
            print("Random Number:", random.randint(a, b))

        elif ch == "2":
            n = int(input("Enter list size: "))
            if n >= 0:
                numbers = [random.randint(1, 100) for i in range(n)]
                print("Random List:", numbers)
            else:
                print("Invalid size!")

        elif ch == "3":
            n = int(input("Enter password length: "))
            if n > 0:
                chars = string.ascii_letters + string.digits + "!@#$%"
                password = "".join(random.choice(chars) for i in range(n))
                print("Generated Password:", password)
            else:
                print("Invalid length!")

        elif ch == "4":
            otp = "".join(random.choices(string.digits, k=6))
            print("Generated OTP:", otp)

        elif ch == "5":
            break

        else:
            print("Invalid choice!")
