#!/usr/bin/env python3
"""
Command-line interface for the algorithms library.

Usage:
    python cli.py --algo dijkstra --input graph.json
    python cli.py --demo
    python cli.py --list
"""

import argparse
import json
import sys
from typing import Any, Dict, List


def parse_graph_json(filepath: str) -> Dict[Any, List]:
    """Parse graph from JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data


def run_dijkstra_demo():
    """Run Dijkstra's algorithm demo."""
    from algorithms.graphs.dijkstra import dijkstra_shortest_path

    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': []
    }

    print("Graph:")
    for node, edges in graph.items():
        print(f"  {node} -> {edges}")

    path, distance = dijkstra_shortest_path(graph, 'A', 'E')
    print(f"\nShortest path from A to E: {' -> '.join(path)}")
    print(f"Total distance: {distance}")


def run_sorting_demo():
    """Run sorting algorithms demo."""
    from algorithms.sorting.quicksort import quicksort
    from algorithms.sorting.mergesort import mergesort
    from algorithms.sorting.heapsort import heapsort

    import time
    import random

    # Generate random array
    size = 10000
    arr = [random.randint(1, 10000) for _ in range(size)]

    algorithms = [
        ("Quicksort", quicksort),
        ("Mergesort", mergesort),
        ("Heapsort", heapsort),
    ]

    print(f"Sorting array of {size} elements:\n")

    for name, algo in algorithms:
        arr_copy = arr.copy()
        start = time.time()
        result = algo(arr_copy)
        end = time.time()

        # Verify sorted
        if name == "Mergesort":
            is_sorted = result == sorted(arr)
        else:
            is_sorted = arr_copy == sorted(arr)

        print(f"  {name:12} : {end - start:.4f}s - {'✓' if is_sorted else '✗'}")


def run_structures_demo():
    """Run data structures demo."""
    from algorithms.data_structures.linked_list import LinkedList
    from algorithms.data_structures.stack import Stack
    from algorithms.data_structures.queue import Queue
    from algorithms.data_structures.hash_table import HashTable
    from algorithms.data_structures.binary_tree import BinarySearchTree

    print("Linked List:")
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.prepend(0)
    print(f"  {ll}")

    print("\nStack:")
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"  {stack}")
    print(f"  Pop: {stack.pop()}")
    print(f"  After pop: {stack}")

    print("\nQueue:")
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(f"  {queue}")
    print(f"  Dequeue: {queue.dequeue()}")
    print(f"  After dequeue: {queue}")

    print("\nHash Table:")
    ht = HashTable()
    ht["name"] = "Alice"
    ht["age"] = 30
    print(f"  {ht}")

    print("\nBinary Search Tree:")
    bst = BinarySearchTree()
    for v in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(v)
    print(f"  Inorder: {bst.inorder_traversal()}")
    print(f"  Height: {bst.height()}")
    print(f"  Min: {bst.min_value()}, Max: {bst.max_value()}")


def run_knapsack_demo():
    """Run knapsack problem demo."""
    from algorithms.dynamic_programming.knapsack import knapsack_01_items

    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 5

    print("0/1 Knapsack Problem")
    print(f"  Weights: {weights}")
    print(f"  Values:  {values}")
    print(f"  Capacity: {capacity}")

    max_value, selected = knapsack_01_items(weights, values, capacity)

    print(f"\n  Maximum value: {max_value}")
    print(f"  Selected items: {selected}")
    print(f"    Total weight: {sum(weights[i] for i in selected)}")
    print(f"    Total value:  {sum(values[i] for i in selected)}")


def run_string_search_demo():
    """Run string search demo."""
    from algorithms.strings.substring_search import kmp_search, boyer_moore_search

    text = "ABABABCABABABCABAB"
    pattern = "ABAB"

    print("String Search Demo")
    print(f"  Text:    '{text}'")
    print(f"  Pattern: '{pattern}'")

    kmp_result = kmp_search(text, pattern)
    bm_result = boyer_moore_search(text, pattern)

    print(f"\n  KMP matches: {kmp_result}")
    print(f"  Boyer-Moore matches: {bm_result}")


def list_algorithms():
    """List all available algorithms."""
    algorithms = {
        "Sorting": ["quicksort", "mergesort", "heapsort"],
        "Data Structures": [
            "array_list", "linked_list", "stack", "queue",
            "hash_table", "binary_tree"
        ],
        "Graphs": ["bfs", "dfs", "dijkstra", "topological_sort"],
        "Dynamic Programming": ["knapsack", "fibonacci"],
        "Strings": ["substring_search", "two_pointers"],
    }

    print("Available Algorithms and Data Structures:\n")
    for category, items in algorithms.items():
        print(f"{category}:")
        for item in items:
            print(f"  - {item}")
        print()


def main():
    parser = argparse.ArgumentParser(description="Algorithms Library CLI")
    parser.add_argument("--algo", type=str, help="Algorithm to run")
    parser.add_argument("--input", type=str, help="Input file path")
    parser.add_argument("--demo", action="store_true", help="Run full demo")
    parser.add_argument("--list", action="store_true", help="List all algorithms")

    args = parser.parse_args()

    if args.list:
        list_algorithms()
        return

    if args.demo:
        print("=" * 60)
        print("ALGORITHMS LIBRARY DEMO")
        print("=" * 60)

        print("\n" + "-" * 30)
        print("SORTING ALGORITHMS")
        print("-" * 30)
        run_sorting_demo()

        print("\n" + "-" * 30)
        print("DATA STRUCTURES")
        print("-" * 30)
        run_structures_demo()

        print("\n" + "-" * 30)
        print("GRAPH ALGORITHMS (Dijkstra)")
        print("-" * 30)
        run_dijkstra_demo()

        print("\n" + "-" * 30)
        print("DYNAMIC PROGRAMMING (Knapsack)")
        print("-" * 30)
        run_knapsack_demo()

        print("\n" + "-" * 30)
        print("STRING ALGORITHMS")
        print("-" * 30)
        run_string_search_demo()

        print("\n" + "=" * 60)
        return

    if args.algo:
        if args.algo == "dijkstra" and args.input:
            graph = parse_graph_json(args.input)
            # ... implementation for running with input file
            print("Running Dijkstra with input file...")
        else:
            print(f"Unknown algorithm or missing input: {args.algo}")
            list_algorithms()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()