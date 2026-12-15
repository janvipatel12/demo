import math

def math_menu():
    while True:
        print("\nMATHEMATICAL OPERATIONS")
        print("1. Calculate Factorial")
        print("2. Compound Interest")
        print("3. Trignometric Calculations")
        print("4. Area Of Shapes")
        print("5. Back to Main Menu")
        
        ch = input("Enter your choice: ")

        if ch == "1":
         n = int(input("Enter a number: "))
         if n >= 0:
                print("Factorial:", math.factorial(n))
         else:
                print("Enter a positive number!")

        elif ch == "2":
            p = float(input("Enter principal amount: "))
            r = float(input("Enter rate of interest: "))
            t = float(input("Enter time in years: "))
            amount = p * (1 + r / 100)**t
            print("Compound Interest:", round(amount - p, 2))

        elif ch == "3":
            angle = float(input("Enter angle in degrees: "))
            rad = math.radians(angle)
            print("Sin:", round(math.sin(rad), 4))
            print("Cos:", round(math.cos(rad), 4))
            print("Tan:", round(math.tan(rad), 4))

        elif ch == "4":
            print("1. Circle")
            print("2. Rectangle")
            print("3. Triangle")

            shape = input("Choose shape: ")

            if shape == "1":
                r=float(input("Enter redius: "))
                print("Area:", math.pi * r * r)
            elif shape == "2":
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                print("Area:", l * w)
            elif shape == "3":
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                print("Area:", 0.5 * b * h)
            else:
                print("Invalid shape!")

        elif ch == "5":
            break
        else:
            print("Invalid choice!")