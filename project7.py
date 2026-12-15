import uuid,math,random,datetime,time
from utilities import datetime_tools, file_tools,math_tools,random_tools

def main():
    while True:
     print("\nWELCOME TO MULTI-UTILITY TOOLKIT")
     print('''choose an option:
     1. Datetime and Time Operations
     2. Mathematical Operations
     3. Random Data Generations
     4. Generate Unique Identifies (UUID)
     5. File Operations
     6. Explore Module Attributes (dir())
     7. Exit''')
     
     ch = input("Enter your choice: ")
     if ch == "1":
       datetime_tools.datetime_menu()

     elif ch == "2":
       math_tools.math_menu()

     elif ch == "3":
        random_tools.random_menu()

     elif ch == "4":
        print("Generated UUID:", uuid.uuid4())

     elif ch == "5":
        file_tools.file_menu()

     elif ch == "6":
        name = input("Enter module name: ") 
        module = {
           "math": math,
           "random": random,
           "datetime": datetime,
           "time": time,
           "uuid": uuid
  } 
        if name in module:
           print("Available Attributes:")
           print(dir(module[name]))
        else:
           print("Module not found!")
           
     elif ch == "7":
        print("Thank you for using Multi-Utility Toolkit!")
        break
     else:
        print("Invalid choice!")

if __name__ == "__main__":
  main()

              


