"""
Breadth-First Search (BFS)

BFS is a graph traversal algorithm that explores all vertices at the present
depth before moving on to vertices at the next depth level.

Time Complexity: O(V + E) where V is vertices and E is edges
Space Complexity: O(V) for the queue and visited set

Use Cases:
    - Finding shortest path in unweighted graphs
    - Web crawling
    - Social network analysis (finding connections within k degrees)
    - GPS navigation (unweighted)
    - Puzzle solving (minimum moves)
    - Network broadcast
"""

from collections import deque
from typing import Dict, List, Set, Any, Optional


def bfs(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    """
    Perform BFS traversal starting from a given vertex.

    Args:
        graph: Adjacency list representation {vertex: [neighbors]}
        start: Starting vertex

    Returns:
        List of vertices in BFS order

    Examples:
        >>> graph = {
        ...     'A': ['B', 'C'],
        ...     'B': ['A', 'D', 'E'],
        ...     'C': ['A', 'F'],
        ...     'D': ['B'],
        ...     'E': ['B', 'F'],
        ...     'F': ['C', 'E']
        ... }
        >>> bfs(graph, 'A')
        ['A', 'B', 'C', 'D', 'E', 'F']
    """
    if start not in graph:
        return []

    visited = set()
    result = []
    queue = deque([start])
    visited.add(start)

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


def bfs_shortest_path(graph: Dict[Any, List[Any]], start: Any, end: Any) -> Optional[List[Any]]:
    """
    Find shortest path between two vertices using BFS.

    Args:
        graph: Adjacency list representation
        start: Starting vertex
        end: Target vertex

    Returns:
        List of vertices forming shortest path, or None if no path exists

    Examples:
        >>> graph = {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}
        >>> bfs_shortest_path(graph, 'A', 'C')
        ['A', 'B', 'C']
    """
    if start not in graph or end not in graph:
        return None

    if start == end:
        return [start]

    visited = set([start])
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        vertex = path[-1]

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]

                if neighbor == end:
                    return new_path

                queue.append(new_path)

    return None


def bfs_levels(graph: Dict[Any, List[Any]], start: Any) -> Dict[Any, int]:
    """
    Find the level (distance) of each vertex from start using BFS.

    Args:
        graph: Adjacency list representation
        start: Starting vertex

    Returns:
        Dictionary mapping vertex to its distance from start

    Examples:
        >>> graph = {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}
        >>> bfs_levels(graph, 'A')
        {'A': 0, 'B': 1, 'C': 2}
    """
    if start not in graph:
        return {}

    levels = {start: 0}
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        for neighbor in graph[vertex]:
            if neighbor not in levels:
                levels[neighbor] = levels[vertex] + 1
                queue.append(neighbor)

    return levels


def bfs_connected_components(graph: Dict[Any, List[Any]]) -> List[Set[Any]]:
    """
    Find all connected components in an undirected graph using BFS.

    Args:
        graph: Adjacency list representation

    Returns:
        List of sets, each containing vertices of a connected component

    Examples:
        >>> graph = {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C']}
        >>> components = bfs_connected_components(graph)
        >>> len(components)
        2
    """
    visited = set()
    components = []

    for vertex in graph:
        if vertex not in visited:
            component = set()
            queue = deque([vertex])
            visited.add(vertex)

            while queue:
                v = queue.popleft()
                component.add(v)

                for neighbor in graph[v]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

            components.append(component)

    return components