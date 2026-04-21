"""Tests for graph algorithms."""

import pytest
from algorithms.graphs.bfs import bfs, bfs_shortest_path, bfs_levels, bfs_connected_components
from algorithms.graphs.dfs import (
    dfs_recursive, dfs_iterative, dfs_all_paths,
    dfs_cycle_detection, dfs_topological_sort
)
from algorithms.graphs.dijkstra import dijkstra, dijkstra_shortest_path, DijkstraWithEarlyExit
from algorithms.graphs.topological_sort import kahn_topological_sort, all_topological_sorts


class TestBFS:
    """Test cases for BFS."""

    @pytest.fixture
    def graph(self):
        return {
            'A': ['B', 'C'],
            'B': ['A', 'D', 'E'],
            'C': ['A', 'F'],
            'D': ['B'],
            'E': ['B', 'F'],
            'F': ['C', 'E']
        }

    def test_bfs_traversal(self, graph):
        result = bfs(graph, 'A')
        assert result[0] == 'A'
        assert set(result[:3]) == {'A', 'B', 'C'}
        assert len(result) == 6

    def test_bfs_shortest_path(self, graph):
        path = bfs_shortest_path(graph, 'A', 'F')
        assert path == ['A', 'C', 'F']

    def test_bfs_levels(self, graph):
        levels = bfs_levels(graph, 'A')
        assert levels['A'] == 0
        assert levels['B'] == 1
        assert levels['C'] == 1
        assert levels['F'] == 2

    def test_bfs_connected_components(self):
        graph = {
            'A': ['B'],
            'B': ['A'],
            'C': ['D'],
            'D': ['C'],
            'E': []
        }
        components = bfs_connected_components(graph)
        assert len(components) == 3


class TestDFS:
    """Test cases for DFS."""

    @pytest.fixture
    def graph(self):
        return {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F'],
            'D': [],
            'E': ['F'],
            'F': []
        }

    def test_dfs_recursive(self, graph):
        result = dfs_recursive(graph, 'A')
        assert result[0] == 'A'
        assert len(result) == 6

    def test_dfs_iterative(self, graph):
        result = dfs_iterative(graph, 'A')
        assert result[0] == 'A'
        assert len(result) == 6

    def test_dfs_all_paths(self, graph):
        paths = dfs_all_paths(graph, 'A', 'F')
        assert len(paths) == 2
        assert ['A', 'C', 'F'] in paths
        assert ['A', 'B', 'E', 'F'] in paths

    def test_cycle_detection(self):
        graph_with_cycle = {
            'A': ['B'],
            'B': ['C'],
            'C': ['A']
        }
        assert dfs_cycle_detection(graph_with_cycle) is True

        graph_without_cycle = {
            'A': ['B'],
            'B': ['C'],
            'C': []
        }
        assert dfs_cycle_detection(graph_without_cycle) is False

    def test_topological_sort(self):
        graph = {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['D'],
            'D': []
        }
        result = dfs_topological_sort(graph)
        assert result.index('A') < result.index('B')
        assert result.index('A') < result.index('C')
        assert result.index('B') < result.index('D')
        assert result.index('C') < result.index('D')


class TestDijkstra:
    """Test cases for Dijkstra's algorithm."""

    @pytest.fixture
    def weighted_graph(self):
        return {
            'A': [('B', 4), ('C', 2)],
            'B': [('C', 1), ('D', 5)],
            'C': [('D', 8), ('E', 10)],
            'D': [('E', 2)],
            'E': []
        }

    def test_dijkstra_distances(self, weighted_graph):
        distances, predecessors = dijkstra(weighted_graph, 'A')
        assert distances['A'] == 0
        assert distances['B'] == 4
        assert distances['C'] == 2
        assert distances['D'] == 7
        assert distances['E'] == 9

    def test_shortest_path(self, weighted_graph):
        path, distance = dijkstra_shortest_path(weighted_graph, 'A', 'E')
        assert path == ['A', 'B', 'D', 'E']
        assert distance == 9

    def test_early_exit(self, weighted_graph):
        dijkstra_ee = DijkstraWithEarlyExit()
        path, distance = dijkstra_ee.shortest_path(weighted_graph, 'A', 'D')
        assert path == ['A', 'B', 'D']
        assert distance == 7


class TestTopologicalSort:
    """Test cases for topological sort."""

    def test_kahn_algorithm(self):
        graph = {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['D'],
            'D': []
        }
        result = kahn_topological_sort(graph)
        assert result is not None
        assert result.index('A') < result.index('B')
        assert result.index('A') < result.index('C')
        assert result.index('B') < result.index('D')
        assert result.index('C') < result.index('D')

    def test_cycle_detection_kahn(self):
        graph_with_cycle = {
            'A': ['B'],
            'B': ['C'],
            'C': ['A']
        }
        result = kahn_topological_sort(graph_with_cycle)
        assert result is None

    def test_all_topological_sorts(self):
        graph = {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['D'],
            'D': []
        }
        sorts = all_topological_sorts(graph)
        assert len(sorts) == 2
        for sort in sorts:
            assert sort.index('A') == 0
            assert sort.index('D') == 3