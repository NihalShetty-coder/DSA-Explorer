from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

class Stack:
    def __init__(self):
        self.items = []
        self.tracker = ComplexityTracker()
    
    def push(self, item):
        self.tracker.start()
        self.items.append(item)
        self.tracker.stats.stack_ops += 1
        self.tracker.end()
        StepLogger.log(f"\nOperation: Push({item})")
        self._display()
        
    def pop(self):
        self.tracker.start()
        if not self.is_empty():
            item = self.items.pop()
            self.tracker.stats.stack_ops += 1
            StepLogger.log(f"\nOperation: Pop -> {item}")
        else:
            StepLogger.log("\nOperation: Pop (Failed - Stack is Empty)")
        self.tracker.end()
        self._display()
        
    def peek(self):
        if not self.is_empty():
            StepLogger.log(f"\nOperation: Peek -> {self.items[-1]}")
        else:
            StepLogger.log("\nOperation: Peek (Failed - Stack is Empty)")
            
    def is_empty(self):
        return len(self.items) == 0
        
    def _display(self):
        StepLogger.log(f"Stack:\n{self.items}")

def interactive_stack():
    stack = Stack()
    while True:
        StepLogger.header("Stack Operations")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Back")
        choice = input("Enter Choice: ")
        if choice == '1':
            val = input("Enter value to push: ")
            stack.push(val)
        elif choice == '2':
            stack.pop()
        elif choice == '3':
            stack.peek()
        elif choice == '4':
            break
        else:
            print("Invalid choice")
