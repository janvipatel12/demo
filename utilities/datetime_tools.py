import datetime
import time

def datetime_menu():
    while True:
        print("\nDATETIME AND THE OPERATIONS")
        print("1. Display Current Date and Time")
        print("2. Diffrence between thwo dates")
        print("3. Custom date format")
        print("4. Stopwatch")
        print("5. Countdown timer")
        print("6. Back to main menu")

        ch = input("Enter your choice: ")

        if ch == "1":
            now = datetime.datetime.now()
            print("Current data and time:", now.strftime("%Y-%M-%d %H:%M:%S"))

        elif ch =="2":
            d1 = input("Enter first date (YYYY-MM-DD): ")
            d2 = input("Enter second date (YYYY-MM-DD): ")
            date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
            date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
            difference = abs((date2 - date1).days)
            print("Differance:", difference, "days")

        elif ch == "3":
            d = input("Enter date(YYYY-MM-DD): ")
            date = datetime.datetime.strptime(d, "%Y-%m-%d")
            print("Formatted Date:", date.strftime("%d-%m-%Y"))

        elif ch == "4":
            start = time.time()
            input("Press Enter to stop stopwatch...")
            end = time.time()
            print("Elapsed time:", round(end- start, 2), "seconds: ")

        elif ch == "5":
            sec = int(input("Enter countdown time in seconds: "))

            while sec > 0:
                print("time left:", sec,"seconds")
                time.sleep(1)
                sec -= 1
            print("time's up!")

        elif ch == "6":
            break
        else:
            print("Invalid Choice! try again.")

if __name__ == "__main__":
    datetime_menu()


