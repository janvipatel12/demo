class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def display(self):
        print("name:", self.name)
        print("age:", self.age)

class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = salary
    def display(self):
        super().display()
        print("employee ID:", self.emp_id)
        print("salary:$", self.salary)

class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department
    def display(self):
        super().display()
        print("department:", self.department)

class Developer(Employee):
    def __init__(self, name, age, emp_id, salary, language):
            super().__init__(name, age, emp_id, salary)
            self.language = language
    def display(self):
            super().display()
            print("language:", self.language)


person =[]
employee=[]
manager=[]

while True:
    print('''choose an operation:
             1. Create a person
             2. Create an employee
             3. Create a manager
             4. Show details
             5. Exit''')
    
    choice=int(input("enter your choice: "))

    if choice==1:
        name=input("enter your name: ")
        age=int(input("enter your age: "))

        person=Person(name, age)
        print(f"Person created with name: {person.name} and age: {person.age}.")


    elif choice==2:
          name=input("enter your name: ")
          age=int(input("enter your age: "))
          emp_id=input("enter Employee ID: ")
          salary=float(input("enter your salary: "))

          employee=Employee(name, age, emp_id, salary)
          print(f"Employee created with name: {employee.name}, age: {employee.age}, ID: {employee.emp_id} and salary: ${employee.salary}.")
        

    elif choice==3:
         name=input("enter your name: ")
         age=int(input("enter your age: "))
         emp_id=input("enter Employee ID: ")
         salary=float(input("enter your salary: "))
         department=input("enter yout department: ")
         
         manager=Manager(name, age, emp_id, salary, department)
         print(f"Manager created with name: {manager.name}, age: {manager.age}, ID: {manager.emp_id}, salary: ${manager.salary} and department: {manager.department}.")

         
    elif choice == 4:
          print('''Choose details to show:
                   1. Person
                   2. Employee
                   3. Manager''')

          option = int(input("Enter your choice: "))

          if option == 1 and Person :
            person.display()
          elif option == 2 and Employee :
            employee.display()  
          elif option == 3 and Manager :
            manager.display()

    elif choice==5:
     print("good bye!")
     break
    else:
         print("invalid choice")

