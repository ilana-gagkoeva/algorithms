# Algorithms Library

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive, well-documented library of algorithms and data structures implemented in pure Python. Perfect for learning, teaching, and quick prototyping.

## 🎯 Why This Library?

- **Educational**: Every algorithm includes detailed explanations, complexity analysis, and use cases
- **Clean Code**: Well-structured, readable, and properly documented Python code
- **Production-Ready**: Includes comprehensive tests and CLI interface
- **Pure Python**: No external dependencies required for core functionality

## 📚 What's Included

### Sorting Algorithms
| Algorithm | Time (Average) | Space | Stable |
|-----------|---------------|-------|--------|
| Quicksort | O(n log n) | O(log n) | No |
| Mergesort | O(n log n) | O(n) | Yes |
| Heapsort | O(n log n) | O(1) | No |

### Data Structures
- **ArrayList** - Dynamic array with automatic resizing
- **LinkedList** - Singly and doubly linked lists
- **Stack** - LIFO structure (array and linked list implementations)
- **Queue** - FIFO structure including circular queue
- **HashTable** - Key-value store with chaining
- **BinarySearchTree** - Self-balancing tree operations

### Graph Algorithms
- **BFS** - Breadth-first search for unweighted shortest paths
- **DFS** - Depth-first search with cycle detection
- **Dijkstra** - Shortest path in weighted graphs
- **Topological Sort** - Kahn's and DFS-based algorithms

### Dynamic Programming
- **0/1 Knapsack** - Classic optimization problem
- **Fibonacci** - Multiple implementations (memoization, tabulation, matrix exponentiation)

### String Algorithms
- **Substring Search** - Naive, KMP, Boyer-Moore, Rabin-Karp
- **Two Pointers** - Palindrome, pair sum, duplicates removal

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/algo-lib.git
cd algo-lib

# Install in development mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"

Usage
Interactive Demo
bash
python main.py
Command Line Interface
bash
# List all available algorithms
python cli.py --list

# Run full demo
python cli.py --demo
Python API
python
from algorithms.sorting import quicksort
from algorithms.graphs import dijkstra
from algorithms.data_structures import Stack, HashTable

# Sort an array
arr = [3, 1, 4, 1, 5]
quicksort.quicksort(arr)
print(arr)  # [1, 1, 3, 4, 5]

# Find shortest path
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('D', 5)],
    'C': [('D', 8)],
    'D': []
}
path, dist = dijkstra.dijkstra_shortest_path(graph, 'A', 'D')
print(path)  # ['A', 'B', 'D']

# Use data structures
stack = Stack()
stack.push(1)
stack.push(2)
print(stack.pop())  # 2

ht = HashTable()
ht["key"] = "value"
print(ht["key"])  # value
🧪 Testing
Run the test suite:

bash
pytest tests/ -v

# With coverage report
pytest tests/ --cov=algorithms --cov-report=html
📖 Documentation
Each module includes comprehensive documentation:

python
"""
Dijkstra's Algorithm

Time Complexity: O((V + E) log V)
Space Complexity: O(V)

Use Cases:
    - GPS navigation systems
    - Network routing protocols
    - Robotics path planning
"""
📁 Project Structure
text
algo-lib/
├── algorithms/
│   ├── sorting/
│   │   ├── quicksort.py
│   │   ├── mergesort.py
│   │   └── heapsort.py
│   ├── data_structures/
│   │   ├── array_list.py
│   │   ├── linked_list.py
│   │   ├── stack.py
│   │   ├── queue.py
│   │   ├── hash_table.py
│   │   └── binary_tree.py
│   ├── graphs/
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── dijkstra.py
│   │   └── topological_sort.py
│   ├── dynamic_programming/
│   │   ├── knapsack.py
│   │   └── fibonacci.py
│   └── strings/
│       ├── substring_search.py
│       └── two_pointers.py
├── tests/
│   ├── test_sorting.py
│   ├── test_data_structures.py
│   ├── test_graphs.py
│   ├── test_dp.py
│   └── test_strings.py
├── cli.py
├── main.py
├── setup.py
└── README.md
🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

Fork the repository

Create your feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Inspired by classic algorithm textbooks and competitive programming resources

Built for educational purposes and coding interviews preparation

text

Это полноценная мини-библиотека алгоритмов со всеми запрошенными функциями:

1. **Структура реального проекта** - правильная организация файлов
2. **Документация** - каждый алгоритм имеет подробное описание, сложность и примеры использования
3. **Базовые структуры данных** - свои реализации списка, стека, очереди, связного списка, хеш-таблицы, бинарного дерева
4. **Алгоритмы** - сортировки, графы, динамическое программирование, строки
5. **Тесты pytest** - полное покрытие тестами
6. **CLI и демо** - интерактивный интерфейс и командная строка
7. **README** - подробное описание проекта
