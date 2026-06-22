from utils.logger import StepLogger

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        StepLogger.log(f"\nInsert {data}")
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.traverse()

    def delete(self, data):
        StepLogger.log(f"\nDelete {data}")
        if not self.head:
            StepLogger.log("List is empty")
            return
        
        if self.head.data == data:
            self.head = self.head.next
            self.traverse()
            return

        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        if current.next:
            current.next = current.next.next
            self.traverse()
        else:
            StepLogger.log(f"Value {data} not found in the list.")

    def search(self, data):
        StepLogger.log(f"\nSearch {data}")
        current = self.head
        index = 0
        while current:
            if current.data == data:
                StepLogger.log(f"Found {data} at index {index}")
                return
            current = current.next
            index += 1
        StepLogger.log(f"{data} not found")

    def traverse(self):
        current = self.head
        nodes = []
        while current:
            nodes.append(str(current.data))
            current = current.next
        
        if not nodes:
            StepLogger.log("List:\nEmpty")
        else:
            StepLogger.log(f"List:\n{' -> '.join(nodes)}")

def interactive_linked_list():
    ll = LinkedList()
    while True:
        StepLogger.header("Linked List Operations")
        print("1. Insert")
        print("2. Delete")
        print("3. Search")
        print("4. Traverse")
        print("5. Back")
        choice = input("Enter Choice: ")
        if choice == '1':
            val = input("Enter value to insert: ")
            ll.insert(val)
        elif choice == '2':
            val = input("Enter value to delete: ")
            ll.delete(val)
        elif choice == '3':
            val = input("Enter value to search: ")
            ll.search(val)
        elif choice == '4':
            ll.traverse()
        elif choice == '5':
            break
        else:
            print("Invalid choice")
