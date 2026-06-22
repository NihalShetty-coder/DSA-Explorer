from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

def linear_search(arr, target):
    tracker = ComplexityTracker()
    tracker.start()
    
    for i, val in enumerate(arr):
        tracker.stats.comparisons += 1
        StepLogger.log(f"\nChecking Index {i}")
        if val == target:
            StepLogger.log("Target Found")
            tracker.end()
            tracker.display("Linear Search", "O(1)", "O(n)", "O(n)", "O(1)")
            return i
            
    StepLogger.log("Target Not Found")
    tracker.end()
    tracker.display("Linear Search", "O(1)", "O(n)", "O(n)", "O(1)")
    return -1

def binary_search(arr, target):
    arr.sort()
    StepLogger.log(f"\nSorted Array for Binary Search:\n{arr}")
    
    tracker = ComplexityTracker()
    tracker.start()
    
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        StepLogger.log(f"\nLeft = {left}\nMid = {mid}\nRight = {right}")
        
        tracker.stats.comparisons += 1
        if arr[mid] == target:
            StepLogger.log("Target Found")
            tracker.end()
            tracker.display("Binary Search", "O(1)", "O(log n)", "O(log n)", "O(1)")
            return mid
            
        tracker.stats.comparisons += 1
        if arr[mid] < target:
            StepLogger.log("Target > Mid\nMove Right Boundary")
            left = mid + 1
        else:
            StepLogger.log("Target < Mid\nMove Left Boundary")
            right = mid - 1
            
    StepLogger.log("\nTarget Not Found")
    tracker.end()
    tracker.display("Binary Search", "O(1)", "O(log n)", "O(log n)", "O(1)")
    return -1

def interactive_searching():
    while True:
        StepLogger.header("Searching Algorithms")
        print("1. Linear Search")
        print("2. Binary Search")
        print("3. Back")
        choice = input("Enter Choice: ")
        if choice in ['1', '2']:
            arr_str = input("Enter array numbers separated by space: ")
            arr = [int(x) for x in arr_str.split()]
            target = int(input("Enter target to search: "))
            
            if choice == '1':
                linear_search(arr, target)
            elif choice == '2':
                binary_search(arr, target)
        elif choice == '3':
            break
        else:
            print("Invalid choice")
