import os
from datetime import datetime

class Journalmanager:
    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        entry = input("\nEnter your journal entry: ")
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open(self.filename, "a")as f:
                f.write(date + "\n" + entry + "\n\n")
            print("Entry added successfully!")

        except Exception as e:
            print("error:", e)

    def view_entries(self):
        try:
             with open(self.filename, "r")as f:
                 print("\nyour journal entries:")
                 print(f.read())

        except FileNotFoundError:
            print("no Entries found!")

    def search_entry(self):
        keyword = input("enter keyword or date to search: ")
        try:
            with open(self.filename, "r") as f:
                entries = f.read().strip().split("\n\n")
            found = False

            for entry in entries:
                if keyword.lower() in entry.lower():
                    print("\nMatching Entries:")
                    print(entry)
                    found = True
            if found == False:
                print("Entry not found.")

        except FileNotFoundError:
            print("File not found.")
            
    def delete_entries(self):
        confirm = input("delete all entries? (yes/no): ")
        if confirm.lower() == "yes": 
            with open(self.filename, "w")as f:
                f.write("")
            print("all entries deleted!")
        else:
            print("Deletion cancelled.")

    def menu(self):
        while True:
         print("\nwelcome to personal journal manager!")
         print('''please select an option:
             1. Add a New Entry
             2. View All Entries
             3. Search for an Entries
             4. Delete All Entries
             5. Exit''')
         
         try:
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    self.add_entry()
                elif choice == 2:
                    self.view_entries()
                elif choice == 3:
                    self.search_entry()
                elif choice == 4:
                    self.delete_entries()
                elif choice == 5:
                    print("Thank you! Goodbye.")
                    break
                else:
                    print("Invalid choice!")
         except ValueError:
                print("Enter a valid number!")

obj=Journalmanager()
obj.menu()

                  
