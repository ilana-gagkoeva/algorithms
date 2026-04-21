"""
Depth-First Search (DFS)

DFS is a graph traversal algorithm that explores as far as possible along each
branch before backtracking.

Time Complexity: O(V + E) where V is vertices and E is edges
Space Complexity: O(V) for the recursion stack (worst case)

Use Cases:
    - Topological sorting
    - Finding connected components
    - Cycle detection
    - Maze solving
    - Path finding in games
    - Generating permutations
"""

from typing import Dict, List, Set, Any, Optional


def dfs_recursive(graph: Dict[Any, List[Any]], start: Any,
                  visited: Optional[Set[Any]] = None) -> List[Any]:
    """
    Perform DFS traversal recursively starting from a given vertex.

    Args:
        graph: Adjacency list representation {vertex: [neighbors]}
        start: Starting vertex
        visited: Set of already visited vertices (for internal use)

    Returns:
        List of vertices in DFS order

    Examples:
        >>> graph = {
        ...     'A': ['B', 'C'],
        ...     'B': ['A', 'D', 'E'],
        ...     'C': ['A', 'F'],
        ...     'D': ['B'],
        ...     'E': ['B', 'F'],
        ...     'F': ['C', 'E']
        ... }
        >>> dfs_recursive(graph, 'A')
        ['A', 'B', 'D', 'E', 'F', 'C']
    """
    if visited is None:
        visited = set()

    if start not in graph:
        return []

    result = []
    visited.add(start)
    result.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            result.extend(dfs_recursive(graph, neighbor, visited))

    return result


def dfs_iterative(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    """
    Perform DFS traversal iteratively using a stack.

    Args:
        graph: Adjacency list representation
        start: Starting vertex

    Returns:
        List of vertices in DFS order

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['D'], 'C': [], 'D': []}
        >>> dfs_iterative(graph, 'A')
        ['A', 'C', 'B', 'D']
    """
    if start not in graph:
        return []

    visited = set()
    result = []
    stack = [start]

    while stack:
        vertex = stack.pop()

        if vertex not in visited:
            visited.add(vertex)
            result.append(vertex)

            # Add neighbors in reverse order to maintain similar order to recursive
            for neighbor in reversed(graph[vertex]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return result


def dfs_all_paths(graph: Dict[Any, List[Any]], start: Any, end: Any,
                  path: Optional[List[Any]] = None) -> List[List[Any]]:
    """
    Find all paths between start and end vertices using DFS.

    Args:
        graph: Adjacency list representation
        start: Starting vertex
        end: Target vertex
        path: Current path (for internal use)

    Returns:
        List of all paths (each path is a list of vertices)

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['C'], 'C': []}
        >>> dfs_all_paths(graph, 'A', 'C')
        [['A', 'B', 'C'], ['A', 'C']]
    """
    if path is None:
        path = []

    path = path + [start]

    if start == end:
        return [path]

    if start not in graph:
        return []

    paths = []
    for neighbor in graph[start]:
        if neighbor not in path:  # Avoid cycles
            new_paths = dfs_all_paths(graph, neighbor, end, path)
            for p in new_paths:
                paths.append(p)

    return paths


def dfs_cycle_detection(graph: Dict[Any, List[Any]]) -> bool:
    """
    Detect if there is a cycle in a directed graph using DFS.

    Args:
        graph: Adjacency list representation

    Returns:
        True if cycle exists, False otherwise

    Examples:
        >>> graph = {'A': ['B'], 'B': ['C'], 'C': ['A']}
        >>> dfs_cycle_detection(graph)
        True
    """
    visited = set()
    rec_stack = set()

    def has_cycle(vertex: Any) -> bool:
        visited.add(vertex)
        rec_stack.add(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                if has_cycle(neighbor):
                    return True
            elif neighbor in rec_stack:
                return True

        rec_stack.remove(vertex)
        return False

    for vertex in graph:
        if vertex not in visited:
            if has_cycle(vertex):
                return True

    return False


def dfs_topological_sort(graph: Dict[Any, List[Any]]) -> List[Any]:
    """
    Perform topological sort on a DAG using DFS.

    Args:
        graph: Adjacency list representation of a DAG

    Returns:
        List of vertices in topological order

    Examples:
        >>> graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []}
        >>> dfs_topological_sort(graph)
        ['A', 'C', 'B', 'D']
    """
    visited = set()
    result = []

    def dfs_visit(vertex: Any) -> None:
        visited.add(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                dfs_visit(neighbor)

        result.append(vertex)

    for vertex in graph:
        if vertex not in visited:
            dfs_visit(vertex)

    return result[::-1]  # Reverse for correct order