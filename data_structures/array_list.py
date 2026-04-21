"""
Dynamic Array (ArrayList)

A custom implementation of a dynamic array that automatically resizes when
capacity is reached, similar to Python's built-in list.

Time Complexity:
    - Access: O(1)
    - Search: O(n)
    - Insert (end): O(1) amortized
    - Insert (middle): O(n)
    - Delete (end): O(1)
    - Delete (middle): O(n)

Space Complexity: O(n)

Use Cases:
    - When you need random access to elements
    - When you primarily add/remove from the end
    - As a building block for more complex data structures
"""

from typing import Any, Iterator, Optional


class ArrayList:
    """
    Custom dynamic array implementation.

    Examples:
        >>> arr = ArrayList()
        >>> arr.append(1)
        >>> arr.append(2)
        >>> arr.append(3)
        >>> print(len(arr))
        3
        >>> print(arr[1])
        2
    """

    def __init__(self, initial_capacity: int = 8):
        """
        Initialize empty array list.

        Args:
            initial_capacity: Starting capacity of the array
        """
        self._data = [None] * initial_capacity
        self._size = 0
        self._capacity = initial_capacity

    def __len__(self) -> int:
        """Return the number of elements in the list."""
        return self._size

    def __getitem__(self, index: int) -> Any:
        """
        Get element at given index.

        Args:
            index: Position to access

        Returns:
            Element at the index

        Raises:
            IndexError: If index is out of bounds
        """
        if not 0 <= index < self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")
        return self._data[index]

    def __setitem__(self, index: int, value: Any) -> None:
        """
        Set element at given index.

        Args:
            index: Position to modify
            value: New value

        Raises:
            IndexError: If index is out of bounds
        """
        if not 0 <= index < self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")
        self._data[index] = value

    def __iter__(self) -> Iterator[Any]:
        """Return iterator over elements."""
        for i in range(self._size):
            yield self._data[i]

    def __str__(self) -> str:
        """String representation of the array."""
        return f"[{', '.join(str(self._data[i]) for i in range(self._size))}]"

    def append(self, value: Any) -> None:
        """
        Add element to the end of the list.

        Args:
            value: Element to add
        """
        if self._size == self._capacity:
            self._resize(self._capacity * 2)

        self._data[self._size] = value
        self._size += 1

    def insert(self, index: int, value: Any) -> None:
        """
        Insert element at given index.

        Args:
            index: Position to insert at
            value: Element to insert

        Raises:
            IndexError: If index is out of bounds
        """
        if not 0 <= index <= self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")

        if self._size == self._capacity:
            self._resize(self._capacity * 2)

        # Shift elements right
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]

        self._data[index] = value
        self._size += 1

    def remove(self, index: int) -> Any:
        """
        Remove and return element at given index.

        Args:
            index: Position to remove from

        Returns:
            Removed element

        Raises:
            IndexError: If index is out of bounds
        """
        if not 0 <= index < self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")

        removed = self._data[index]

        # Shift elements left
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]

        self._data[self._size - 1] = None
        self._size -= 1

        # Shrink if necessary
        if self._size < self._capacity // 4 and self._capacity > 8:
            self._resize(self._capacity // 2)

        return removed

    def pop(self) -> Any:
        """
        Remove and return the last element.

        Returns:
            Last element

        Raises:
            IndexError: If list is empty
        """
        if self._size == 0:
            raise IndexError("pop from empty list")
        return self.remove(self._size - 1)

    def index_of(self, value: Any) -> int:
        """
        Find the first occurrence of a value.

        Args:
            value: Value to find

        Returns:
            Index of first occurrence, or -1 if not found
        """
        for i in range(self._size):
            if self._data[i] == value:
                return i
        return -1

    def _resize(self, new_capacity: int) -> None:
        """Resize the internal array to new capacity."""
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    @property
    def size(self) -> int:
        """Return the number of elements."""
        return self._size

    @property
    def capacity(self) -> int:
        """Return the current capacity."""
        return self._capacity

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0