from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

class Queue:
    def __init__(self):
        self.items = []
        self.tracker = ComplexityTracker()
    
    def enqueue(self, item):
        self.tracker.start()
        self.items.append(item)
        self.tracker.stats.queue_ops += 1
        self.tracker.end()
        StepLogger.log(f"\nOperation: Enqueue({item})")
        self._display()
        
    def dequeue(self):
        self.tracker.start()
        if not self.is_empty():
            item = self.items.pop(0)
            self.tracker.stats.queue_ops += 1
            StepLogger.log(f"\nOperation: Dequeue -> {item}")
        else:
            StepLogger.log("\nOperation: Dequeue (Failed - Queue is Empty)")
        self.tracker.end()
        self._display()
        
    def front(self):
        if not self.is_empty():
            StepLogger.log(f"\nOperation: Front -> {self.items[0]}")
        else:
            StepLogger.log("\nOperation: Front (Failed - Queue is Empty)")

    def rear(self):
        if not self.is_empty():
            StepLogger.log(f"\nOperation: Rear -> {self.items[-1]}")
        else:
            StepLogger.log("\nOperation: Rear (Failed - Queue is Empty)")
            
    def is_empty(self):
        return len(self.items) == 0
        
    def _display(self):
        StepLogger.log(f"Queue:\n{self.items}")

def interactive_queue():
    queue = Queue()
    while True:
        StepLogger.header("Queue Operations")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Front")
        print("4. Rear")
        print("5. Back")
        choice = input("Enter Choice: ")
        if choice == '1':
            val = input("Enter value to enqueue: ")
            queue.enqueue(val)
        elif choice == '2':
            queue.dequeue()
        elif choice == '3':
            queue.front()
        elif choice == '4':
            queue.rear()
        elif choice == '5':
            break
        else:
            print("Invalid choice")
