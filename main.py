#!/usr/bin/env python3
"""
Algorithms Library - Main entry point

This is a comprehensive library of algorithms and data structures
implemented in Python for educational purposes.

Usage:
    python main.py          - Run interactive demo
    python cli.py --help    - Use command-line interface
"""

import sys


def interactive_demo():
    """Run interactive demo."""
    print("\n" + "=" * 60)
    print("  WELCOME TO ALGORITHMS LIBRARY")
    print("=" * 60)

    while True:
        print("\nChoose a category:")
        print("  1. Sorting Algorithms")
        print("  2. Data Structures")
        print("  3. Graph Algorithms")
        print("  4. Dynamic Programming")
        print("  5. String Algorithms")
        print("  6. Run all demos")
        print("  0. Exit")

        try:
            choice = input("\nEnter choice: ").strip()

            if choice == "0":
                print("\nGoodbye!")
                break
            elif choice == "1":
                from cli import run_sorting_demo
                run_sorting_demo()
            elif choice == "2":
                from cli import run_structures_demo
                run_structures_demo()
            elif choice == "3":
                from cli import run_dijkstra_demo
                run_dijkstra_demo()
            elif choice == "4":
                from cli import run_knapsack_demo
                run_knapsack_demo()
            elif choice == "5":
                from cli import run_string_search_demo
                run_string_search_demo()
            elif choice == "6":
                import subprocess
                subprocess.run([sys.executable, "cli.py", "--demo"])
            else:
                print("Invalid choice. Please try again.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    interactive_demo()