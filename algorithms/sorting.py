from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

def bubble_sort(arr):
    arr = list(arr)
    n = len(arr)
    tracker = ComplexityTracker()
    tracker.start()
    
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            tracker.stats.comparisons += 1
            StepLogger.log(f"\nCompare {arr[j]} and {arr[j+1]}")
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                tracker.stats.swaps += 1
                StepLogger.log(f"Swap Performed\nArray:\n{arr}")
        if not swapped:
            break
            
    tracker.end()
    tracker.display("Bubble Sort", "O(n)", "O(n²)", "O(n²)", "O(1)")
    return arr

def selection_sort(arr):
    arr = list(arr)
    n = len(arr)
    tracker = ComplexityTracker()
    tracker.start()
    
    for i in range(n):
        min_idx = i
        StepLogger.log(f"\nCurrent Minimum at index {min_idx} (Value: {arr[min_idx]})")
        for j in range(i+1, n):
            tracker.stats.comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
                StepLogger.log(f"New Minimum found at index {min_idx} (Value: {arr[min_idx]})")
                
        tracker.stats.swaps += 1
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        StepLogger.log(f"Swap Position {i} with {min_idx}\nArray:\n{arr}")
        
    tracker.end()
    tracker.display("Selection Sort", "O(n²)", "O(n²)", "O(n²)", "O(1)")
    return arr

def merge_sort_wrapper(arr):
    arr = list(arr)
    tracker = ComplexityTracker()
    tracker.start()
    
    def merge_sort(a):
        if len(a) > 1:
            mid = len(a) // 2
            L = a[:mid]
            R = a[mid:]

            tracker.stats.recursive_calls += 2
            StepLogger.log(f"\nSplit:\n{a}\nLeft:\n{L}\nRight:\n{R}")

            merge_sort(L)
            merge_sort(R)

            i = j = k = 0

            while i < len(L) and j < len(R):
                tracker.stats.comparisons += 1
                if L[i] < R[j]:
                    a[k] = L[i]
                    i += 1
                else:
                    a[k] = R[j]
                    j += 1
                k += 1

            while i < len(L):
                a[k] = L[i]
                i += 1
                k += 1

            while j < len(R):
                a[k] = R[j]
                j += 1
                k += 1
                
            StepLogger.log(f"\nMerge Operation Result:\n{a}")
            
    merge_sort(arr)
    tracker.end()
    tracker.display("Merge Sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)")
    return arr

def interactive_sorting():
    while True:
        StepLogger.header("Sorting Algorithms")
        print("1. Bubble Sort")
        print("2. Selection Sort")
        print("3. Merge Sort")
        print("4. Back")
        choice = input("Enter Choice: ")
        if choice in ['1', '2', '3']:
            arr_str = input("Enter numbers separated by space: ")
            arr = [int(x) for x in arr_str.split()]
            if choice == '1':
                bubble_sort(arr)
            elif choice == '2':
                selection_sort(arr)
            elif choice == '3':
                merge_sort_wrapper(arr)
        elif choice == '4':
            break
        else:
            print("Invalid choice")
