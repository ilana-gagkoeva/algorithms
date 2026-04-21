"""
Quicksort Algorithm

QuickSort is a divide-and-conquer algorithm that works by selecting a 'pivot'
element and partitioning the array around it.

Time Complexity:
    - Best/Average: O(n log n)
    - Worst: O(n²) when array is already sorted and pivot is first/last element
Space Complexity: O(log n) due to recursion stack

Use Cases:
    - General purpose sorting when average-case performance matters
    - When in-place sorting is required
    - Often faster than merge sort due to better cache locality
"""

from typing import List, TypeVar

T = TypeVar('T')


def quicksort(arr: List[T], low: int = 0, high: int = None) -> List[T]:
    """
    Sort an array using the quicksort algorithm.

    Args:
        arr: List of comparable elements
        low: Starting index (default 0)
        high: Ending index (default len(arr)-1)

    Returns:
        Sorted list (sorting is done in-place)

    Examples:
        >>> arr = [3, 6, 8, 10, 1, 2, 1]
        >>> quicksort(arr)
        >>> print(arr)
        [1, 1, 2, 3, 6, 8, 10]
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = _partition(arr, low, high)
        quicksort(arr, low, pivot_index - 1)
        quicksort(arr, pivot_index + 1, high)

    return arr


def _partition(arr: List[T], low: int, high: int) -> int:
    """
    Partition the array using the last element as pivot.

    Args:
        arr: List to partition
        low: Starting index
        high: Ending index (pivot position)

    Returns:
        Final position of the pivot
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_three_way(arr: List[T], low: int = 0, high: int = None) -> List[T]:
    """
    Three-way quicksort that handles duplicate keys efficiently.

    Time Complexity: O(n log n) average, O(n) for arrays with few unique keys

    Args:
        arr: List of comparable elements
        low: Starting index
        high: Ending index

    Returns:
        Sorted list (in-place)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        lt, gt = _partition_three_way(arr, low, high)
        quicksort_three_way(arr, low, lt - 1)
        quicksort_three_way(arr, gt + 1, high)

    return arr


def _partition_three_way(arr: List[T], low: int, high: int) -> tuple:
    """Three-way partition for quicksort with duplicates."""
    pivot = arr[low]
    lt = low
    i = low + 1
    gt = high

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1

    return lt, gt