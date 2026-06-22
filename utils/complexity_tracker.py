import time
from dataclasses import dataclass
from utils.logger import StepLogger

@dataclass
class Statistics:
    comparisons: int = 0
    swaps: int = 0
    recursive_calls: int = 0
    max_depth: int = 0
    nodes_visited: int = 0
    queue_ops: int = 0
    stack_ops: int = 0
    execution_time: float = 0.0

class ComplexityTracker:
    def __init__(self):
        self.stats = Statistics()
        self.start_time = 0

    def start(self):
        self.stats = Statistics()
        self.start_time = time.perf_counter()

    def end(self):
        self.stats.execution_time = time.perf_counter() - self.start_time

    def display(self, algorithm_name: str, best: str, average: str, worst: str, space: str):
        StepLogger.log(f"\n--- {algorithm_name} ---")
        StepLogger.log(f"Theoretical Complexity:")
        StepLogger.log(f"Best Case: {best}")
        StepLogger.log(f"Average Case: {average}")
        StepLogger.log(f"Worst Case: {worst}")
        StepLogger.log(f"Space Complexity: {space}\n")
        
        StepLogger.log(f"Execution Statistics:")
        if self.stats.comparisons > 0:
            StepLogger.log(f"Comparisons: {self.stats.comparisons}")
        if self.stats.swaps > 0:
            StepLogger.log(f"Swaps: {self.stats.swaps}")
        if self.stats.recursive_calls > 0:
            StepLogger.log(f"Recursive Calls: {self.stats.recursive_calls}")
        if self.stats.max_depth > 0:
            StepLogger.log(f"Maximum Depth: {self.stats.max_depth}")
        if self.stats.nodes_visited > 0:
            StepLogger.log(f"Nodes Visited: {self.stats.nodes_visited}")
        if self.stats.queue_ops > 0:
            StepLogger.log(f"Queue Operations: {self.stats.queue_ops}")
        if self.stats.stack_ops > 0:
            StepLogger.log(f"Stack Operations: {self.stats.stack_ops}")
        
        StepLogger.log(f"Execution Time: {self.stats.execution_time:.6f} sec")
        StepLogger.log(f"{'-' * 40}\n")
