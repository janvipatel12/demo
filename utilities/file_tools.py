def file_menu():
    while True:
        print("\nFILE OPERATIONS")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to a main menu")

        ch = input("Enter your choice:")

        if ch == "1":
            name=input("Enter File name: ")
            with open(name, "w")as f:
                pass
            print("File created successfully!")

        elif ch == "2":
            name = input("Enter File name: ")
            data = input("Enter data to write: ")
            with open(name, "w")as f:
                f.write(data)
            print("Data written successfully!")

        elif ch == "3":
            name = input("Enter File name: ")
            try:
                with open(name, "r")as f:
                    print("File Content")
                    print(f.read())
            except FileNotFoundError:
                print("File not found!")

        elif ch == "4":
            name = input("Enter File name: ")
            data = input("Enter data to append: ")
            with open(name, "a")as f:
                f.write(data + "\n")
            print("Data appende successfully!")

        elif ch == "5":
            break
        else:
            print("Invalid choice!")
        
                
        
                