"""
Singly Linked List

A linear data structure where elements are stored in nodes, and each node
points to the next node in the sequence.

Time Complexity:
    - Access: O(n)
    - Search: O(n)
    - Insert (head): O(1)
    - Insert (tail): O(1) with tail pointer, O(n) without
    - Insert (middle): O(n)
    - Delete (head): O(1)
    - Delete (tail): O(n)
    - Delete (middle): O(n)

Space Complexity: O(n)

Use Cases:
    - When frequent insertion/deletion at the beginning is needed
    - Implementing stacks and queues
    - When you don't need random access
    - Building blocks for more complex structures (graphs, hash tables with chaining)
"""

from typing import Any, Iterator, Optional


class Node:
    """Node in a singly linked list."""

    def __init__(self, data: Any):
        self.data = data
        self.next: Optional['Node'] = None

    def __repr__(self) -> str:
        return f"Node({self.data})"


class LinkedList:
    """
    Singly linked list implementation.

    Examples:
        >>> ll = LinkedList()
        >>> ll.append(1)
        >>> ll.append(2)
        >>> ll.prepend(0)
        >>> print(len(ll))
        3
        >>> print(ll)
        [0 -> 1 -> 2]
    """

    def __init__(self):
        """Initialize empty linked list."""
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self._size: int = 0

    def __len__(self) -> int:
        """Return the number of nodes in the list."""
        return self._size

    def __iter__(self) -> Iterator[Any]:
        """Iterate over the list's elements."""
        current = self.head
        while current:
            yield current.data
            current = current.next

    def __str__(self) -> str:
        """String representation of the list."""
        if not self.head:
            return "[]"
        elements = [str(node.data) for node in self]
        return "[" + " -> ".join(elements) + "]"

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
        node = self._get_node(index)
        return node.data

    def __setitem__(self, index: int, value: Any) -> None:
        """
        Set element at given index.

        Args:
            index: Position to modify
            value: New value

        Raises:
            IndexError: If index is out of bounds
        """
        node = self._get_node(index)
        node.data = value

    def _get_node(self, index: int) -> Node:
        """Get node at given index."""
        if not 0 <= index < self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")

        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def append(self, data: Any) -> None:
        """
        Add element to the end of the list.

        Args:
            data: Element to add
        """
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def prepend(self, data: Any) -> None:
        """
        Add element to the beginning of the list.

        Args:
            data: Element to add
        """
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self._size += 1

    def insert(self, index: int, data: Any) -> None:
        """
        Insert element at given index.

        Args:
            index: Position to insert at
            data: Element to insert

        Raises:
            IndexError: If index is out of bounds
        """
        if index == 0:
            self.prepend(data)
            return
        elif index == self._size:
            self.append(data)
            return

        if not 0 <= index < self._size:
            raise IndexError(f"Index {index} out of bounds for size {self._size}")

        prev = self._get_node(index - 1)
        new_node = Node(data)
        new_node.next = prev.next
        prev.next = new_node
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

        if index == 0:
            removed = self.head.data
            self.head = self.head.next
            if self._size == 1:
                self.tail = None
        else:
            prev = self._get_node(index - 1)
            removed = prev.next.data
            prev.next = prev.next.next
            if index == self._size - 1:
                self.tail = prev

        self._size -= 1
        return removed

    def remove_value(self, value: Any) -> bool:
        """
        Remove first occurrence of value.

        Args:
            value: Value to remove

        Returns:
            True if value was found and removed, False otherwise
        """
        if not self.head:
            return False

        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            if self._size == 0:
                self.tail = None
            return True

        current = self.head
        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                self._size -= 1
                if current.next is None:
                    self.tail = current
                return True
            current = current.next

        return False

    def index_of(self, value: Any) -> int:
        """
        Find the first occurrence of a value.

        Args:
            value: Value to find

        Returns:
            Index of first occurrence, or -1 if not found
        """
        current = self.head
        index = 0
        while current:
            if current.data == value:
                return index
            current = current.next
            index += 1
        return -1

    def reverse(self) -> None:
        """Reverse the linked list in-place."""
        prev = None
        current = self.head
        self.tail = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    @property
    def size(self) -> int:
        """Return the number of elements."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0


class DoublyNode:
    """Node in a doubly linked list."""

    def __init__(self, data: Any):
        self.data = data
        self.prev: Optional['DoublyNode'] = None
        self.next: Optional['DoublyNode'] = None


class DoublyLinkedList:
    """
    Doubly linked list implementation with bidirectional traversal.

    Examples:
        >>> dll = DoublyLinkedList()
        >>> dll.append(1)
        >>> dll.append(2)
        >>> dll.prepend(0)
        >>> print(len(dll))
        3
    """

    def __init__(self):
        """Initialize empty doubly linked list."""
        self.head: Optional[DoublyNode] = None
        self.tail: Optional[DoublyNode] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        current = self.head
        while current:
            yield current.data
            current = current.next

    def __str__(self) -> str:
        if not self.head:
            return "[]"
        elements = [str(x) for x in self]
        return "[" + " <-> ".join(elements) + "]"

    def append(self, data: Any) -> None:
        """Add element to the end."""
        new_node = DoublyNode(data)

        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        self._size += 1

    def prepend(self, data: Any) -> None:
        """Add element to the beginning."""
        new_node = DoublyNode(data)

        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self._size += 1

    def remove_last(self) -> Any:
        """Remove and return the last element."""
        if not self.tail:
            raise IndexError("remove from empty list")

        removed = self.tail.data

        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self._size -= 1
        return removed

    def remove_first(self) -> Any:
        """Remove and return the first element."""
        if not self.head:
            raise IndexError("remove from empty list")

        removed = self.head.data

        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self._size -= 1
        return removed

    @property
    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0