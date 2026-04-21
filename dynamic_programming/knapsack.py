"""
Knapsack Problem (0/1)

Given weights and values of n items, put these items in a knapsack of capacity W
to get the maximum total value. Each item can be used at most once.

Time Complexity: O(n * W) where n is number of items, W is capacity
Space Complexity: O(n * W) for 2D DP, O(W) for 1D optimized

Use Cases:
    - Resource allocation
    - Budget optimization
    - Cargo loading
    - Investment portfolio selection
    - Cutting stock problems
"""

from typing import List, Tuple


def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Solve 0/1 knapsack problem using dynamic programming.

    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity

    Returns:
        Maximum possible value

    Examples:
        >>> weights = [2, 3, 4, 5]
        >>> values = [3, 4, 5, 6]
        >>> capacity = 5
        >>> knapsack_01(weights, values, capacity)
        7  # Items with weights 2 and 3 (values 3 + 4)
    """
    n = len(weights)

    # dp[i][w] = max value using first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                # Max of including or excluding the item
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - weights[i - 1]] + values[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


def knapsack_01_items(weights: List[int], values: List[int],
                      capacity: int) -> Tuple[int, List[int]]:
    """
    Solve 0/1 knapsack and return both maximum value and selected items.

    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity

    Returns:
        Tuple of (maximum value, list of selected item indices)

    Examples:
        >>> weights = [2, 3, 4, 5]
        >>> values = [3, 4, 5, 6]
        >>> capacity = 5
        >>> value, items = knapsack_01_items(weights, values, capacity)
        >>> value
        7
        >>> items
        [0, 1]  # First two items (indices 0 and 1)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - weights[i - 1]] + values[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack to find selected items
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)
            w -= weights[i - 1]

    selected.reverse()
    return dp[n][capacity], selected


def knapsack_01_optimized(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Space-optimized 0/1 knapsack using 1D DP array.

    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity

    Returns:
        Maximum possible value
    """
    n = len(weights)
    dp = [0] * (capacity + 1)

    for i in range(n):
        # Traverse backwards to avoid reusing items
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]


def unbounded_knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Solve unbounded knapsack where items can be used multiple times.

    Args:
        weights: List of item weights
        values: List of item values
        capacity: Maximum weight capacity

    Returns:
        Maximum possible value

    Examples:
        >>> weights = [2, 3, 4]
        >>> values = [3, 4, 5]
        >>> capacity = 6
        >>> unbounded_knapsack(weights, values, capacity)
        9  # Three items of weight 2 (value 3 * 3)
    """
    dp = [0] * (capacity + 1)

    for w in range(1, capacity + 1):
        for i in range(len(weights)):
            if weights[i] <= w:
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]