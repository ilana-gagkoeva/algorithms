"""
Fibonacci Sequence with Dynamic Programming

The Fibonacci sequence is defined as:
F(0) = 0, F(1) = 1
F(n) = F(n-1) + F(n-2) for n > 1

Time Complexity: O(n) with memoization/tabulation
Space Complexity: O(n) with memoization, O(1) optimized

Use Cases:
    - Classic DP example
    - Teaching recursion and optimization
    - Population growth models
    - Financial market analysis (Fibonacci retracement)
"""

from typing import Dict


def fibonacci_recursive(n: int) -> int:
    """
    Naive recursive Fibonacci (exponential time).

    Time Complexity: O(2^n) - very slow for n > 30

    Args:
        n: Position in Fibonacci sequence

    Returns:
        nth Fibonacci number
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_memoization(n: int, memo: Dict[int, int] = None) -> int:
    """
    Fibonacci with memoization (top-down DP).

    Time Complexity: O(n)
    Space Complexity: O(n)

    Args:
        n: Position in Fibonacci sequence
        memo: Memoization dictionary (for internal use)

    Returns:
        nth Fibonacci number

    Examples:
        >>> fibonacci_memoization(10)
        55
    """
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]


def fibonacci_tabulation(n: int) -> int:
    """
    Fibonacci with tabulation (bottom-up DP).

    Time Complexity: O(n)
    Space Complexity: O(n)

    Args:
        n: Position in Fibonacci sequence

    Returns:
        nth Fibonacci number
    """
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def fibonacci_optimized(n: int) -> int:
    """
    Space-optimized Fibonacci using only two variables.

    Time Complexity: O(n)
    Space Complexity: O(1)

    Args:
        n: Position in Fibonacci sequence

    Returns:
        nth Fibonacci number

    Examples:
        >>> fibonacci_optimized(50)
        12586269025
    """
    if n <= 1:
        return n

    prev2, prev1 = 0, 1

    for _ in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current

    return prev1


def fibonacci_sequence(n: int) -> list:
    """
    Generate the first n Fibonacci numbers.

    Args:
        n: Number of Fibonacci numbers to generate

    Returns:
        List of first n Fibonacci numbers

    Examples:
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]

    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])

    return sequence


def fibonacci_matrix(n: int) -> int:
    """
    Fibonacci using matrix exponentiation (O(log n) time).

    Time Complexity: O(log n)
    Space Complexity: O(1)

    Args:
        n: Position in Fibonacci sequence

    Returns:
        nth Fibonacci number

    Examples:
        >>> fibonacci_matrix(100)
        354224848179261915075
    """
    if n <= 1:
        return n

    def matrix_multiply(a: list, b: list) -> list:
        """Multiply two 2x2 matrices."""
        return [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0],
             a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0],
             a[1][0] * b[0][1] + a[1][1] * b[1][1]]
        ]

    def matrix_power(matrix: list, power: int) -> list:
        """Compute matrix^power using binary exponentiation."""
        result = [[1, 0], [0, 1]]  # Identity matrix
        base = matrix

        while power > 0:
            if power & 1:
                result = matrix_multiply(result, base)
            base = matrix_multiply(base, base)
            power >>= 1

        return result

    # Fibonacci matrix: [[1, 1], [1, 0]]
    fib_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_power(fib_matrix, n - 1)

    return result_matrix[0][0]