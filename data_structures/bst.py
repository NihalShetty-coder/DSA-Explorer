from utils.logger import StepLogger

class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        key = int(key)
        StepLogger.log(f"\nInserting {key}")
        if self.root is None:
            self.root = TreeNode(key)
            StepLogger.log("Inserted as Root")
            return
        
        self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if key < node.key:
            StepLogger.log(f"Current Node: {node.key}\nMove Left")
            if node.left is None:
                node.left = TreeNode(key)
                StepLogger.log(f"Inserted {key} to the left of {node.key}")
            else:
                self._insert_recursive(node.left, key)
        else:
            StepLogger.log(f"Current Node: {node.key}\nMove Right")
            if node.right is None:
                node.right = TreeNode(key)
                StepLogger.log(f"Inserted {key} to the right of {node.key}")
            else:
                self._insert_recursive(node.right, key)

    def search(self, key):
        key = int(key)
        StepLogger.log(f"\nSearching {key}")
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            StepLogger.log("Not Found")
            return False
        
        StepLogger.log(f"Current Node: {node.key}")
        if node.key == key:
            StepLogger.log(f"Found {key}")
            return True
        
        if key < node.key:
            StepLogger.log("Move Left")
            return self._search_recursive(node.left, key)
        else:
            StepLogger.log("Move Right")
            return self._search_recursive(node.right, key)

    def inorder(self):
        StepLogger.log("\nInorder Traversal:")
        res = []
        self._inorder_recursive(self.root, res)
        StepLogger.log(" -> ".join(map(str, res)))

    def _inorder_recursive(self, node, res):
        if node:
            self._inorder_recursive(node.left, res)
            res.append(node.key)
            self._inorder_recursive(node.right, res)

def interactive_bst():
    bst = BST()
    while True:
        StepLogger.header("BST Operations")
        print("1. Insert")
        print("2. Search")
        print("3. Inorder Traversal")
        print("4. Back")
        choice = input("Enter Choice: ")
        if choice == '1':
            val = input("Enter value to insert: ")
            bst.insert(val)
        elif choice == '2':
            val = input("Enter value to search: ")
            bst.search(val)
        elif choice == '3':
            bst.inorder()
        elif choice == '4':
            break
        else:
            print("Invalid choice")
