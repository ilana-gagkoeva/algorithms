"""
Dijkstra's Algorithm

Dijkstra's algorithm finds the shortest paths from a source vertex to all other
vertices in a weighted graph with non-negative edge weights.

Time Complexity: O((V + E) log V) with binary heap
Space Complexity: O(V)

Use Cases:
    - GPS navigation systems
    - Network routing protocols (OSPF)
    - Finding shortest path in weighted graphs
    - Robotics path planning
    - Traffic management systems
"""

import heapq
from typing import Dict, List, Tuple, Optional, Any


def dijkstra(graph: Dict[Any, List[Tuple[Any, float]]], start: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]:
    """
    Find shortest paths from start to all vertices using Dijkstra's algorithm.

    Args:
        graph: Adjacency list with weights {vertex: [(neighbor, weight), ...]}
        start: Starting vertex

    Returns:
        Tuple of (distances, predecessors)
        distances: Dictionary mapping vertex to shortest distance from start
        predecessors: Dictionary mapping vertex to its predecessor in shortest path

    Examples:
        >>> graph = {
        ...     'A': [('B', 4), ('C', 2)],
        ...     'B': [('C', 1), ('D', 5)],
        ...     'C': [('D', 8), ('E', 10)],
        ...     'D': [('E', 2)],
        ...     'E': []
        ... }
        >>> distances, predecessors = dijkstra(graph, 'A')
        >>> distances['D']
        7.0
    """
    if start not in graph:
        return {}, {}

    # Initialize distances
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    # Initialize predecessors
    predecessors = {vertex: None for vertex in graph}

    # Priority queue: (distance, vertex)
    pq = [(0, start)]
    visited = set()

    while pq:
        current_dist, current_vertex = heapq.heappop(pq)

        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        # If we found a longer path, skip
        if current_dist > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            if neighbor not in graph:
                continue

            distance = current_dist + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_vertex
                heapq.heappush(pq, (distance, neighbor))

    return distances, predecessors


def dijkstra_shortest_path(graph: Dict[Any, List[Tuple[Any, float]]],
                           start: Any, end: Any) -> Tuple[Optional[List[Any]], float]:
    """
    Find shortest path between start and end vertices.

    Args:
        graph: Adjacency list with weights
        start: Starting vertex
        end: Target vertex

    Returns:
        Tuple of (path, distance). Path is None if no path exists.

    Examples:
        >>> graph = {'A': [('B', 1)], 'B': [('C', 2)], 'C': []}
        >>> path, dist = dijkstra_shortest_path(graph, 'A', 'C')
        >>> path
        ['A', 'B', 'C']
        >>> dist
        3.0
    """
    distances, predecessors = dijkstra(graph, start)

    if end not in distances or distances[end] == float('inf'):
        return None, float('inf')

    # Reconstruct path
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = predecessors[current]

    path.reverse()
    return path, distances[end]


class DijkstraWithEarlyExit:
    """
    Dijkstra implementation with early exit when target is reached.

    Useful when you only need shortest path to one destination.
    """

    def shortest_path(self, graph: Dict[Any, List[Tuple[Any, float]]],
                      start: Any, end: Any) -> Tuple[Optional[List[Any]], float]:
        """
        Find shortest path with early exit.

        Args:
            graph: Adjacency list with weights
            start: Starting vertex
            end: Target vertex

        Returns:
            Tuple of (path, distance)
        """
        if start not in graph or end not in graph:
            return None, float('inf')

        if start == end:
            return [start], 0.0

        distances = {start: 0}
        predecessors = {start: None}
        pq = [(0, start)]
        visited = set()

        while pq:
            current_dist, current_vertex = heapq.heappop(pq)

            if current_vertex in visited:
                continue

            visited.add(current_vertex)

            if current_vertex == end:
                # Reconstruct path
                path = []
                curr = end
                while curr is not None:
                    path.append(curr)
                    curr = predecessors[curr]
                return path[::-1], current_dist

            for neighbor, weight in graph.get(current_vertex, []):
                if neighbor in visited:
                    continue

                distance = current_dist + weight

                if neighbor not in distances or distance < distances[neighbor]:
                    distances[neighbor] = distance
                    predecessors[neighbor] = current_vertex
                    heapq.heappush(pq, (distance, neighbor))

        return None, float('inf')