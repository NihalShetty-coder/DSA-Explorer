from utils.logger import StepLogger
from utils.complexity_tracker import ComplexityTracker

def bfs(graph, start):
    tracker = ComplexityTracker()
    tracker.start()
    
    visited = set()
    queue = [start]
    
    while queue:
        StepLogger.log(f"\nQueue: {queue}")
        node = queue.pop(0)
        tracker.stats.queue_ops += 1
        
        if node not in visited:
            StepLogger.log(f"Visit {node}")
            visited.add(node)
            tracker.stats.nodes_visited += 1
            
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
                    tracker.stats.queue_ops += 1
                    
    tracker.end()
    tracker.display("Breadth First Search (BFS)", "O(V + E)", "O(V + E)", "O(V + E)", "O(V)")
    return visited

def dfs(graph, start):
    tracker = ComplexityTracker()
    tracker.start()
    visited = set()
    
    def dfs_recursive(node, depth):
        tracker.stats.recursive_calls += 1
        tracker.stats.max_depth = max(tracker.stats.max_depth, depth)
        
        if node not in visited:
            StepLogger.log(f"\nVisit {node}")
            visited.add(node)
            tracker.stats.nodes_visited += 1
            
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    dfs_recursive(neighbor, depth + 1)
            StepLogger.log(f"Backtrack from {node}")
            
    dfs_recursive(start, 1)
    tracker.end()
    tracker.display("Depth First Search (DFS)", "O(V + E)", "O(V + E)", "O(V + E)", "O(V)")
    return visited

def interactive_graph():
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }
    
    while True:
        StepLogger.header("Graph Algorithms (Using predefined Graph)")
        print(f"Graph: {graph}")
        print("1. BFS")
        print("2. DFS")
        print("3. Back")
        choice = input("Enter Choice: ")
        
        if choice in ['1', '2']:
            start = input("Enter start node (e.g. A): ").upper()
            if start not in graph:
                print("Node not in graph. Try again.")
                continue
                
            if choice == '1':
                bfs(graph, start)
            elif choice == '2':
                dfs(graph, start)
        elif choice == '3':
            break
        else:
            print("Invalid choice")
