from flask import Flask, request, jsonify, render_template
from utils.logger import StepLogger

# Algorithms
from algorithms.sorting import bubble_sort, selection_sort, merge_sort_wrapper
from algorithms.searching import linear_search, binary_search
from algorithms.graph import bfs, dfs
from algorithms.recursion import factorial_wrapper, fibonacci_wrapper

# Data Structures
from data_structures.array import Array
from data_structures.stack import Stack
from data_structures.queue import Queue
from data_structures.linked_list import LinkedList
from data_structures.bst import BST

app = Flask(__name__)

# Single instances for Data Structure demos across the web page
demo_array = Array()
demo_stack = Stack()
demo_queue = Queue()
demo_ll = LinkedList()
demo_bst = BST()

# Default graph for web demo
GRAPH_DEMO = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/execute', methods=['POST'])
def execute():
    data = request.json
    category = data.get('category')
    algo = data.get('algorithm')
    
    # Safely parse array input
    arr_str = data.get('array', '')
    arr = []
    if arr_str:
        arr = [int(x.strip()) for x in arr_str.split(',') if x.strip().lstrip('-').isdigit()]
        
    target = data.get('target')

    StepLogger.clear()

    try:
        # --- ALGORITHMS ---
        if category == 'sorting':
            if not arr:
                StepLogger.log("Please provide a valid array.")
            elif algo == 'bubble': bubble_sort(arr)
            elif algo == 'selection': selection_sort(arr)
            elif algo == 'merge': merge_sort_wrapper(arr)
            
        elif category == 'searching':
            if not arr:
                StepLogger.log("Please provide a valid array.")
            elif target is None or not str(target).lstrip('-').isdigit():
                StepLogger.log("Please provide a valid target number.")
            else:
                target = int(target)
                if algo == 'linear': linear_search(arr, target)
                elif algo == 'binary': binary_search(arr, target)

        elif category == 'graph':
            start_node = data.get('start_node', '').strip().upper()
            StepLogger.log(f"Using Pre-defined Graph:\n{GRAPH_DEMO}\n")
            if not start_node or start_node not in GRAPH_DEMO:
                StepLogger.log("Please provide a valid start node (A, B, C, D, E, or F).")
            else:
                if algo == 'bfs': bfs(GRAPH_DEMO, start_node)
                elif algo == 'dfs': dfs(GRAPH_DEMO, start_node)

        elif category == 'recursion':
            n_str = str(data.get('n_value', '')).strip()
            if not n_str.isdigit():
                StepLogger.log("Please provide a valid integer for N.")
            else:
                n = int(n_str)
                if algo == 'factorial': factorial_wrapper(n)
                elif algo == 'fibonacci': fibonacci_wrapper(n)
                
        # --- DATA STRUCTURES ---
        elif category in ['array_ds', 'stack_ds', 'queue_ds', 'll_ds', 'bst_ds']:
            action = data.get('action')
            index = data.get('index')
            value = data.get('value')
            
            # Array
            if category == 'array_ds':
                if action == 'insert': demo_array.insert(index, value)
                elif action == 'delete': demo_array.delete(index)
                elif action == 'update': demo_array.update(index, value)
                elif action == 'search': demo_array.search(value)
                elif action == 'traverse': demo_array.traverse()

            # Stack
            elif category == 'stack_ds':
                if action == 'push': demo_stack.push(value)
                elif action == 'pop': demo_stack.pop()
                elif action == 'peek': demo_stack.peek()
                elif action == 'view': demo_stack._display()

            # Queue
            elif category == 'queue_ds':
                if action == 'enqueue': demo_queue.enqueue(value)
                elif action == 'dequeue': demo_queue.dequeue()
                elif action == 'front': demo_queue.front()
                elif action == 'rear': demo_queue.rear()
                elif action == 'view': demo_queue._display()

            # Linked List
            elif category == 'll_ds':
                if action == 'insert': demo_ll.insert(value)
                elif action == 'delete': demo_ll.delete(value)
                elif action == 'search': demo_ll.search(value)
                elif action == 'traverse': demo_ll.traverse()

            # BST
            elif category == 'bst_ds':
                if action == 'insert': 
                    if str(value).lstrip('-').isdigit():
                        demo_bst.insert(value)
                    else:
                        StepLogger.log("BST requires integer values.")
                elif action == 'search':
                    if str(value).lstrip('-').isdigit():
                        demo_bst.search(value)
                    else:
                        StepLogger.log("BST requires integer values.")
                elif action == 'inorder': demo_bst.inorder()
                
    except Exception as e:
        StepLogger.log(f"\nError occurred: {str(e)}")

    logs = StepLogger.get_logs()
    return jsonify({"logs": "\n".join(logs)})

if __name__ == '__main__':
    print("Starting Flask Server...")
    app.run(debug=True, port=5000)
