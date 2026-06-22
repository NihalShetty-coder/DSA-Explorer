from utils.logger import StepLogger

class Array:
    def __init__(self):
        self.items = []

    def insert(self, index, value):
        try:
            index = int(index)
            # Handle out of bounds gracefully for educational purposes
            if index < 0 or index > len(self.items):
                StepLogger.log(f"\nOperation Failed: Index {index} is out of bounds for current size {len(self.items)}.")
                return
                
            StepLogger.log(f"\nInserting '{value}' at index {index}")
            self.items.insert(index, value)
            self.traverse()
        except ValueError:
            StepLogger.log("Invalid index. Must be an integer.")

    def delete(self, index):
        try:
            index = int(index)
            if 0 <= index < len(self.items):
                val = self.items.pop(index)
                StepLogger.log(f"\nDeleted '{val}' from index {index}")
                # Log shifting concept
                if index < len(self.items):
                    StepLogger.log(f"Shifted elements from index {index+1} to {len(self.items)} left by one position.")
                self.traverse()
            else:
                StepLogger.log(f"\nOperation Failed: Index {index} out of bounds.")
        except ValueError:
            StepLogger.log("Invalid index. Must be an integer.")

    def update(self, index, value):
        try:
            index = int(index)
            if 0 <= index < len(self.items):
                old_val = self.items[index]
                self.items[index] = value
                StepLogger.log(f"\nUpdated index {index}: '{old_val}' -> '{value}'")
                self.traverse()
            else:
                StepLogger.log(f"\nOperation Failed: Index {index} out of bounds.")
        except ValueError:
            StepLogger.log("Invalid index. Must be an integer.")

    def search(self, value):
        StepLogger.log(f"\nSearching for '{value}' (Linear Search)")
        for i, val in enumerate(self.items):
            StepLogger.log(f"Checking index {i} -> {val}")
            if str(val) == str(value):
                StepLogger.log(f"Found '{value}' at index {i}!")
                return
        StepLogger.log(f"Value '{value}' not found in the array.")

    def traverse(self):
        if not self.items:
            StepLogger.log("Array:\n[] (Empty)")
        else:
            formatted_items = ", ".join([f"[{i}]: {val}" for i, val in enumerate(self.items)])
            StepLogger.log(f"Array:\n[{formatted_items}]\nRaw: {self.items}")

def interactive_array():
    arr = Array()
    while True:
        StepLogger.header("Array Operations")
        print("1. Insert")
        print("2. Delete")
        print("3. Update")
        print("4. Search")
        print("5. Traverse")
        print("6. Back")
        choice = input("Enter Choice: ")
        if choice == '1':
            idx = input("Enter index (e.g., 0 for beginning): ")
            val = input("Enter value: ")
            arr.insert(idx, val)
        elif choice == '2':
            idx = input("Enter index to delete: ")
            arr.delete(idx)
        elif choice == '3':
            idx = input("Enter index to update: ")
            val = input("Enter new value: ")
            arr.update(idx, val)
        elif choice == '4':
            val = input("Enter value to search: ")
            arr.search(val)
        elif choice == '5':
            arr.traverse()
        elif choice == '6':
            break
        else:
            print("Invalid choice")
