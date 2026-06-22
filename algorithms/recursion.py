from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

def factorial_wrapper(n):
    tracker = ComplexityTracker()
    tracker.start()
    
    def factorial(n, depth):
        tracker.stats.recursive_calls += 1
        tracker.stats.max_depth = max(tracker.stats.max_depth, depth)
        indent = "  " * depth
        StepLogger.log(f"{indent}Call factorial({n})")
        
        if n == 0 or n == 1:
            StepLogger.log(f"{indent}Return 1")
            return 1
            
        res = n * factorial(n - 1, depth + 1)
        StepLogger.log(f"{indent}Return {res}")
        return res
        
    result = factorial(n, 0)
    tracker.end()
    tracker.display("Factorial (Recursion)", "O(n)", "O(n)", "O(n)", "O(n)")
    return result

def fibonacci_wrapper(n):
    tracker = ComplexityTracker()
    tracker.start()
    
    def fib(n, depth, prefix=""):
        tracker.stats.recursive_calls += 1
        tracker.stats.max_depth = max(tracker.stats.max_depth, depth)
        
        StepLogger.log(f"{prefix}fib({n})")
        
        if n <= 1:
            return n
            
        new_prefix1 = prefix.replace("├──", "│  ").replace("└──", "   ") + "├── "
        left = fib(n - 1, depth + 1, new_prefix1)
        
        new_prefix2 = prefix.replace("├──", "│  ").replace("└──", "   ") + "└── "
        right = fib(n - 2, depth + 1, new_prefix2)
        
        return left + right

    result = fib(n, 0)
    tracker.end()
    tracker.display("Fibonacci (Recursion)", "O(2^n)", "O(2^n)", "O(2^n)", "O(n)")
    return result

def interactive_recursion():
    while True:
        StepLogger.header("Recursion Visualizer")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Back")
        choice = input("Enter Choice: ")
        
        if choice in ['1', '2']:
            try:
                n = int(input("Enter n: "))
                if choice == '1':
                    factorial_wrapper(n)
                elif choice == '2':
                    fibonacci_wrapper(n)
            except ValueError:
                print("Invalid input. Please enter an integer.")
        elif choice == '3':
            break
        else:
            print("Invalid choice")
