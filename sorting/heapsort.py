"""
Heapsort Algorithm

HeapSort is a comparison-based sorting algorithm that uses a binary heap data
structure. It first builds a max-heap, then repeatedly extracts the maximum element.

Time Complexity: O(n log n) in all cases
Space Complexity: O(1) - in-place sorting

Use Cases:
    - When in-place sorting with guaranteed O(n log n) is needed
    - Sorting large datasets with limited memory
    - When you need to find k smallest/largest elements (partial sorting)
"""

from typing import List, TypeVar

T = TypeVar('T')


def heapsort(arr: List[T]) -> List[T]:
    """
    Sort an array using the heapsort algorithm.

    Args:
        arr: List of comparable elements

    Returns:
        Sorted list (in-place)

    Examples:
        >>> arr = [12, 11, 13, 5, 6, 7]
        >>> heapsort(arr)
        >>> print(arr)
        [5, 6, 7, 11, 12, 13]
    """
    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0)

    return arr


def _heapify(arr: List[T], n: int, i: int) -> None:
    """
    Maintain heap property for a subtree rooted at index i.

    Args:
        arr: Array representation of heap
        n: Size of the heap
        i: Root index of the subtree
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _heapify(arr, n, largest)


def heap_push(heap: List[T], item: T) -> None:
    """
    Push an item onto the max-heap.

    Args:
        heap: Max-heap list
        item: Item to add
    """
    heap.append(item)
    _sift_up(heap, len(heap) - 1)


def heap_pop(heap: List[T]) -> T:
    """
    Pop the maximum item from the heap.

    Args:
        heap: Max-heap list

    Returns:
        Maximum element

    Raises:
        IndexError: If heap is empty
    """
    if not heap:
        raise IndexError("pop from empty heap")

    if len(heap) == 1:
        return heap.pop()

    max_item = heap[0]
    heap[0] = heap.pop()
    _heapify(heap, len(heap), 0)

    return max_item


def _sift_up(heap: List[T], i: int) -> None:
    """Move an element up the heap to maintain heap property."""
    parent = (i - 1) // 2

    if parent >= 0 and heap[parent] < heap[i]:
        heap[parent], heap[i] = heap[i], heap[parent]
        _sift_up(heap, parent)