
import numpy as np

class DataAnalytics:

    def __init__(self):
        self.data = None

    def create_array(self):
        print("\n1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            values = list(map(int, input("Enter elements: ").split()))
            self.data = np.array(values)

        elif choice == 2:
            rows = int(input("Enter rows: "))
            cols = int(input("Enter columns: "))
            values = list(map(int, input("Enter elements: ").split()))
            self.data = np.array(values).reshape(rows, cols)

        elif choice == 3:
            layers = int(input("Enter layers: "))
            rows = int(input("Enter rows: "))
            cols = int(input("Enter columns: "))
            values = list(map(int, input("Enter elements: ").split()))
            self.data = np.array(values).reshape(layers, rows, cols)

        else:
            print("Invalid choice")
            return

        print("Array created successfully:")
        print(self.data)

        print("\n1. Indexing")
        print("2. Slicing")
        option = int(input("Enter choice: "))

        if option == 1:
            index = int(input("Enter index: "))
            print("Element:", self.data.flat[index])

        elif option == 2:
            start = int(input("Enter start: "))
            end = int(input("Enter end: "))
            print("Sliced Array:", self.data.flat[start:end])

    def get_array(self):
        size = self.data.size
        values = list(map(int, input("Enter second array elements: ").split()))

        if len(values) != size:
            print("Enter exactly", size, "elements.")
            return None

        return np.array(values).reshape(self.data.shape)

    def mathematical_operations(self):
        other = self.get_array()

        if other is None:
            return

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = int(input("Enter choice: "))

        if choice == 1:
            print("Result:", self.data + other)

        elif choice == 2:
            print("Result:", self.data - other)

        elif choice == 3:
            print("Result:", self.data * other)

        elif choice == 4:
            if np.any(other == 0):
                print("Division by zero is not allowed.")
            else:
                print("Result:", self.data / other)

        else:
            print("Invalid choice")

    def combine_split(self):
        print("\n1. Combine Arrays")
        print("2. Split Array")

        choice = int(input("Enter choice: "))

        if choice == 1:
            other = self.get_array()

            if other is not None:
                print("Combined Array:")
                print(np.concatenate((self.data, other), axis=0))

        elif choice == 2:
            parts = int(input("Enter number of parts: "))

            if parts > 0 and parts <= self.data.shape[0]:
                print("Split Array:")
                print(np.array_split(self.data, parts, axis=0))
            else:
                print("Invalid number of parts.")

        else:
            print("Invalid choice")

    def search_sort_filter(self):
        print("\n1. Search")
        print("2. Sort")
        print("3. Filter")

        choice = int(input("Enter choice: "))

        if choice == 1:
            number = int(input("Enter value to search: "))
            print("Position:", np.argwhere(self.data == number))

        elif choice == 2:
            print("Sorted Array:")
            print(np.sort(self.data, axis=None))

        elif choice == 3:
            number = int(input("Enter filter value: "))
            print("Filtered Values:")
            print(self.data[self.data > number])

        else:
            print("Invalid choice")

    def statistics(self):
        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")

        choice = int(input("Enter choice: "))

        if choice == 1:
            print("Sum:", np.sum(self.data))

        elif choice == 2:
            print("Mean:", np.mean(self.data))

        elif choice == 3:
            print("Median:", np.median(self.data))

        elif choice == 4:
            print("Standard Deviation:", np.std(self.data))

        elif choice == 5:
            print("Variance:", np.var(self.data))

        else:
            print("Invalid choice")

    @classmethod
    def show_name(cls):
        print("\nNumPy Analyzer")

    @staticmethod
    def welcome():
        print("Welcome to the NumPy Analyzer!")


obj = DataAnalytics()
obj.welcome()
obj.show_name()

while True:

    print("\n========================================")
    print("Choose an option:")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.create_array()

    elif obj.data is None and choice in [2, 3, 4, 5]:
        print("Please create an array first.")

    elif choice == 2:
        obj.mathematical_operations()

    elif choice == 3:
        obj.combine_split()

    elif choice == 4:
        obj.search_sort_filter()

    elif choice == 5:
        obj.statistics()

    elif choice == 6:
        print("Thank you for using NumPy Analyzer! Goodbye!")
        break

    else:
        print("Invalid choice")
