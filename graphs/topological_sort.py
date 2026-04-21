"""
Topological Sorting

Topological sorting orders vertices in a Directed Acyclic Graph (DAG) such that
for every directed edge (u, v), vertex u comes before v in the ordering.

Time Complexity: O(V + E)
Space Complexity: O(V)

Use Cases:
    - Build systems (determining compilation order)
    - Task scheduling with dependencies
    - Course prerequisite planning
    - Package dependency resolution
    - Instruction scheduling in compilers
"""

from collections import deque
from typing import Dict, List, Any, Optional


def kahn_topological_sort(graph: Dict[Any, List[Any]]) -> Optional[List[Any]]:
    """
    Perform topological sort using Kahn's algorithm (BFS-based).

    Args:
        graph: Adjacency list representation of a DAG

    Returns:
        List of vertices in topological order, or None if graph has a cycle

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []}
        >>> kahn_topological_sort(graph)
        ['A', 'B', 'C', 'D']
    """
    # Calculate in-degree for each vertex
    in_degree = {vertex: 0 for vertex in graph}

    for vertex in graph:
        for neighbor in graph[vertex]:
            in_degree[neighbor] = in_degree.get(neighbor, 0) + 1

    # Queue of vertices with no incoming edges
    queue = deque([v for v in graph if in_degree[v] == 0])
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Check for cycle
    if len(result) != len(graph):
        return None  # Graph has a cycle

    return result


def dfs_topological_sort(graph: Dict[Any, List[Any]]) -> Optional[List[Any]]:
    """
    Perform topological sort using DFS.

    Args:
        graph: Adjacency list representation

    Returns:
        List of vertices in topological order, or None if graph has a cycle

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []}
        >>> dfs_topological_sort(graph)
        ['A', 'C', 'B', 'D']
    """
    WHITE = 0  # Unvisited
    GRAY = 1   # Visiting
    BLACK = 2  # Visited

    color = {vertex: WHITE for vertex in graph}
    result = []

    def dfs_visit(vertex: Any) -> bool:
        """Return True if cycle detected."""
        color[vertex] = GRAY

        for neighbor in graph.get(vertex, []):
            if color.get(neighbor, BLACK) == WHITE:
                if dfs_visit(neighbor):
                    return True
            elif color[neighbor] == GRAY:
                return True  # Back edge found - cycle detected

        color[vertex] = BLACK
        result.append(vertex)
        return False

    for vertex in graph:
        if color[vertex] == WHITE:
            if dfs_visit(vertex):
                return None  # Cycle detected

    return result[::-1]


def all_topological_sorts(graph: Dict[Any, List[Any]]) -> List[List[Any]]:
    """
    Generate all possible topological orderings of a DAG.

    Args:
        graph: Adjacency list representation of a DAG

    Returns:
        List of all topological orderings

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []}
        >>> sorts = all_topological_sorts(graph)
        >>> len(sorts)
        2
    """
    in_degree = {v: 0 for v in graph}
    for v in graph:
        for neighbor in graph[v]:
            in_degree[neighbor] += 1

    result = []
    visited = set()

    def backtrack(path: List[Any]) -> None:
        if len(path) == len(graph):
            result.append(path[:])
            return

        for v in graph:
            if v not in visited and in_degree[v] == 0:
                # Choose
                visited.add(v)
                path.append(v)

                # Reduce in-degree of neighbors
                for neighbor in graph[v]:
                    in_degree[neighbor] -= 1

                # Explore
                backtrack(path)

                # Backtrack
                for neighbor in graph[v]:
                    in_degree[neighbor] += 1

                path.pop()
                visited.remove(v)

    backtrack([])
    return result