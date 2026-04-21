"""
Two Pointers Technique

The two pointers technique uses two pointers to traverse a data structure,
often reducing time complexity from O(n²) to O(n).

Time Complexity: Usually O(n)
Space Complexity: O(1)

Use Cases:
    - Finding pairs in sorted array
    - String palindrome checking
    - Removing duplicates
    - Sliding window problems
    - Merging sorted arrays
"""

from typing import List, Tuple, Optional


def is_palindrome(s: str) -> bool:
    """
    Check if a string is a palindrome using two pointers.

    Time Complexity: O(n)
    Space Complexity: O(1)

    Args:
        s: Input string

    Returns:
        True if palindrome, False otherwise

    Examples:
        >>> is_palindrome("racecar")
        True
        >>> is_palindrome("hello")
        False
    """
    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True


def find_pair_sum(arr: List[int], target: int) -> Optional[Tuple[int, int]]:
    """
    Find a pair of numbers in a sorted array that sum to target.

    Time Complexity: O(n)
    Space Complexity: O(1)

    Args:
        arr: Sorted array of integers
        target: Target sum

    Returns:
        Tuple of (index1, index2) or None if not found

    Examples:
        >>> find_pair_sum([1, 2, 3, 4, 6], 6)
        (1, 3)  # arr[1] + arr[3] = 2 + 4 = 6
    """
    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]

        if current_sum == target:
            return left, right
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return None


def find_all_pairs_sum(arr: List[int], target: int) -> List[Tuple[int, int]]:
    """
    Find all pairs in a sorted array that sum to target.

    Args:
        arr: Sorted array of integers
        target: Target sum

    Returns:
        List of tuples (index1, index2)

    Examples:
        >>> find_all_pairs_sum([1, 2, 3, 4, 5, 6], 7)
        [(0, 5), (1, 4), (2, 3)]
    """
    result = []
    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]

        if current_sum == target:
            result.append((left, right))
            left += 1
            right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return result


def remove_duplicates(arr: List[int]) -> int:
    """
    Remove duplicates from sorted array in-place and return new length.

    Time Complexity: O(n)
    Space Complexity: O(1)

    Args:
        arr: Sorted array of integers

    Returns:
        Length of array after removing duplicates

    Examples:
        >>> arr = [1, 1, 2, 2, 3, 4, 4]
        >>> new_len = remove_duplicates(arr)
        >>> new_len
        4
        >>> arr[:new_len]
        [1, 2, 3, 4]
    """
    if not arr:
        return 0

    write_ptr = 1

    for read_ptr in range(1, len(arr)):
        if arr[read_ptr] != arr[read_ptr - 1]:
            arr[write_ptr] = arr[read_ptr]
            write_ptr += 1

    return write_ptr


def merge_sorted_arrays(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Merge two sorted arrays using two pointers.

    Time Complexity: O(n + m)
    Space Complexity: O(n + m)

    Args:
        arr1: First sorted array
        arr2: Second sorted array

    Returns:
        Merged sorted array

    Examples:
        >>> merge_sorted_arrays([1, 3, 5], [2, 4, 6])
        [1, 2, 3, 4, 5, 6]
    """
    result = []
    i, j = 0, 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    # Append remaining elements
    result.extend(arr1[i:])
    result.extend(arr2[j:])

    return result


def max_area_container(heights: List[int]) -> int:
    """
    Find maximum area of water container using two pointers.

    Args:
        heights: List of wall heights

    Returns:
        Maximum area

    Examples:
        >>> max_area_container([1, 8, 6, 2, 5, 4, 8, 3, 7])
        49
    """
    left, right = 0, len(heights) - 1
    max_area = 0

    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area = max(max_area, area)

        # Move the pointer pointing to shorter height
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return max_area


def three_sum(arr: List[int], target: int) -> List[Tuple[int, int, int]]:
    """
    Find all triplets that sum to target using two pointers.

    Time Complexity: O(n²)
    Space Complexity: O(1) excluding output

    Args:
        arr: Array of integers
        target: Target sum

    Returns:
        List of triplets (indices)

    Examples:
        >>> three_sum([-1, 0, 1, 2, -1, -4], 0)
        [(0, 1, 2), (0, 3, 4)]
    """
    arr_with_idx = [(val, idx) for idx, val in enumerate(arr)]
    arr_with_idx.sort(key=lambda x: x[0])

    n = len(arr)
    result = []

    for i in range(n - 2):
        if i > 0 and arr_with_idx[i][0] == arr_with_idx[i - 1][0]:
            continue

        left, right = i + 1, n - 1

        while left < right:
            current_sum = arr_with_idx[i][0] + arr_with_idx[left][0] + arr_with_idx[right][0]

            if current_sum == target:
                result.append((
                    arr_with_idx[i][1],
                    arr_with_idx[left][1],
                    arr_with_idx[right][1]
                ))
                left += 1
                right -= 1

                # Skip duplicates
                while left < right and arr_with_idx[left][0] == arr_with_idx[left - 1][0]:
                    left += 1
                while left < right and arr_with_idx[right][0] == arr_with_idx[right + 1][0]:
                    right -= 1

            elif current_sum < target:
                left += 1
            else:
                right -= 1

    return result