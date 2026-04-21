"""
Stack Data Structure

A stack is a linear data structure that follows the Last-In-First-Out (LIFO)
principle. Elements are added and removed from the same end (the top).

Time Complexity:
    - Push: O(1)
    - Pop: O(1)
    - Peek: O(1)
    - Search: O(n)

Space Complexity: O(n)

Use Cases:
    - Function call stack / recursion simulation
    - Undo/redo functionality
    - Expression evaluation and syntax parsing
    - Backtracking algorithms (DFS, maze solving)
    - Browser history navigation
"""

from typing import Any, Iterator, Optional


class Stack:
    """
    Stack implementation using a dynamic array.

    Examples:
        >>> stack = Stack()
        >>> stack.push(1)
        >>> stack.push(2)
        >>> stack.push(3)
        >>> print(stack.pop())
        3
        >>> print(stack.peek())
        2
        >>> print(len(stack))
        2
    """

    def __init__(self):
        """Initialize empty stack."""
        self._items = []

    def __len__(self) -> int:
        """Return the number of elements in the stack."""
        return len(self._items)

    def __iter__(self) -> Iterator[Any]:
        """Iterate from top to bottom."""
        return reversed(self._items)

    def __str__(self) -> str:
        """String representation of the stack."""
        if not self._items:
            return "Stack([])"
        elements = [str(x) for x in reversed(self._items)]
        return "Stack([" + ", ".join(elements) + "])"

    def push(self, item: Any) -> None:
        """
        Push an item onto the top of the stack.

        Args:
            item: Item to push
        """
        self._items.append(item)

    def pop(self) -> Any:
        """
        Remove and return the top item from the stack.

        Returns:
            Top item

        Raises:
            IndexError: If stack is empty
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """
        Return the top item without removing it.

        Returns:
            Top item

        Raises:
            IndexError: If stack is empty
        """
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def clear(self) -> None:
        """Remove all elements from the stack."""
        self._items.clear()

    def size(self) -> int:
        """Return the number of elements in the stack."""
        return len(self._items)


class LinkedListStack:
    """
    Stack implementation using a linked list.

    This implementation doesn't require dynamic array resizing.
    """

    def __init__(self):
        """Initialize empty stack."""
        from algorithms.data_structures.linked_list import Node
        self._top: Optional[Node] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        from algorithms.data_structures.linked_list import Node
        new_node = Node(item)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self) -> Any:
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        item = self._top.data
        self._top = self._top.next
        self._size -= 1
        return item

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._top.data

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size