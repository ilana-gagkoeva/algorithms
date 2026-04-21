"""
Mergesort Algorithm

MergeSort is a divide-and-conquer algorithm that divides the array into halves,
recursively sorts them, and then merges the sorted halves.

Time Complexity: O(n log n) in all cases (best, average, worst)
Space Complexity: O(n) for auxiliary array

Use Cases:
    - When stable sorting is required (preserves relative order of equal elements)
    - Sorting linked lists (O(1) extra space in that case)
    - External sorting of large datasets
    - When worst-case O(n log n) is guaranteed needed
"""

from typing import List, TypeVar

T = TypeVar('T')


def mergesort(arr: List[T]) -> List[T]:
    """
    Sort an array using the mergesort algorithm.

    Args:
        arr: List of comparable elements

    Returns:
        New sorted list (original remains unchanged)

    Examples:
        >>> arr = [38, 27, 43, 3, 9, 82, 10]
        >>> sorted_arr = mergesort(arr)
        >>> print(sorted_arr)
        [3, 9, 10, 27, 38, 43, 82]
    """
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    return _merge(left, right)


def _merge(left: List[T], right: List[T]) -> List[T]:
    """Merge two sorted arrays into a single sorted array."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def mergesort_inplace(arr: List[T], low: int = 0, high: int = None) -> List[T]:
    """
    In-place mergesort implementation.

    Note: Still uses O(n) auxiliary space during merge step.

    Args:
        arr: List to sort
        low: Starting index
        high: Ending index

    Returns:
        Sorted list (in-place)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        mid = (low + high) // 2
        mergesort_inplace(arr, low, mid)
        mergesort_inplace(arr, mid + 1, high)
        _merge_inplace(arr, low, mid, high)

    return arr


def _merge_inplace(arr: List[T], low: int, mid: int, high: int) -> None:
    """Merge two sorted subarrays in-place."""
    left = arr[low:mid + 1]
    right = arr[mid + 1:high + 1]

    i = j = 0
    k = low

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1