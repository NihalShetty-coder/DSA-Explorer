from utils.logger import StepLogger
from data_structures.stack import interactive_stack
from data_structures.queue import interactive_queue
from data_structures.linked_list import interactive_linked_list
from data_structures.bst import interactive_bst
from data_structures.array import interactive_array
from algorithms.sorting import interactive_sorting
from algorithms.searching import interactive_searching
from algorithms.graph import interactive_graph
from algorithms.recursion import interactive_recursion

class MenuSystem:
    @staticmethod
    def data_structures_menu():
        while True:
            StepLogger.header("Data Structures")
            print("1. Array")
            print("2. Stack")
            print("3. Queue")
            print("4. Linked List")
            print("5. Binary Search Tree")
            print("6. Back")
            choice = input("Enter Choice: ")
            
            if choice == '1':
                interactive_array()
            elif choice == '2':
                interactive_stack()
            elif choice == '3':
                interactive_queue()
            elif choice == '4':
                interactive_linked_list()
            elif choice == '5':
                interactive_bst()
            elif choice == '6':
                break
            else:
                print("Invalid Choice")

    @staticmethod
    def main_menu():
        while True:
            print("\n====================================")
            print("DSA Algorithm Explorer".center(36))
            print("====================================")
            print("1. Data Structures")
            print("2. Sorting Algorithms")
            print("3. Searching Algorithms")
            print("4. Graph Algorithms")
            print("5. Recursion Visualizer")
            print("6. Exit")
            print("====================================")
            choice = input("Enter Choice: ")

            if choice == '1':
                MenuSystem.data_structures_menu()
            elif choice == '2':
                interactive_sorting()
            elif choice == '3':
                interactive_searching()
            elif choice == '4':
                interactive_graph()
            elif choice == '5':
                interactive_recursion()
            elif choice == '6':
                print("Exiting...")
                break
            else:
                print("Invalid Choice")
