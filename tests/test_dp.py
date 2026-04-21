"""Tests for dynamic programming algorithms."""

import pytest
from algorithms.dynamic_programming.knapsack import (
    knapsack_01, knapsack_01_items, knapsack_01_optimized, unbounded_knapsack
)
from algorithms.dynamic_programming.fibonacci import (
    fibonacci_memoization, fibonacci_tabulation,
    fibonacci_optimized, fibonacci_matrix, fibonacci_sequence
)


class TestKnapsack:
    """Test cases for knapsack problem."""

    @pytest.fixture
    def knapsack_data(self):
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 6]
        capacity = 5
        return weights, values, capacity

    def test_knapsack_01(self, knapsack_data):
        weights, values, capacity = knapsack_data
        result = knapsack_01(weights, values, capacity)
        assert result == 7  # Items with weights 2 and 3

    def test_knapsack_01_items(self, knapsack_data):
        weights, values, capacity = knapsack_data
        value, items = knapsack_01_items(weights, values, capacity)
        assert value == 7
        assert set(items) == {0, 1}  # Items at indices 0 and 1

    def test_knapsack_01_optimized(self, knapsack_data):
        weights, values, capacity = knapsack_data
        result = knapsack_01_optimized(weights, values, capacity)
        assert result == 7

    def test_knapsack_edge_cases(self):
        assert knapsack_01([], [], 10) == 0
        assert knapsack_01([5], [10], 3) == 0
        assert knapsack_01([5], [10], 5) == 10

    def test_unbounded_knapsack(self):
        weights = [2, 3, 4]
        values = [3, 4, 5]
        capacity = 6
        result = unbounded_knapsack(weights, values, capacity)
        assert result == 9  # Three items of weight 2


class TestFibonacci:
    """Test cases for Fibonacci algorithms."""

    @pytest.mark.parametrize("fib_func", [
        fibonacci_memoization,
        fibonacci_tabulation,
        fibonacci_optimized,
        fibonacci_matrix,
    ])
    @pytest.mark.parametrize("n,expected", [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (10, 55),
        (20, 6765),
    ])
    def test_fibonacci(self, fib_func, n, expected):
        assert fib_func(n) == expected

    def test_fibonacci_sequence(self):
        seq = fibonacci_sequence(10)
        assert seq == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_fibonacci_matrix_large(self):
        assert fibonacci_matrix(50) == 12586269025
        