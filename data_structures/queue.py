"""
Queue Data Structure

A queue is a linear data structure that follows the First-In-First-Out (FIFO)
principle. Elements are added at the rear and removed from the front.

Time Complexity:
    - Enqueue: O(1)
    - Dequeue: O(1)
    - Peek: O(1)
    - Search: O(n)

Space Complexity: O(n)

Use Cases:
    - BFS in graphs and trees
    - Task scheduling
    - Request handling in web servers
    - Print spooling
    - Message queues in distributed systems
    - Breadth-first traversal
"""

from typing import Any, Iterator, Optional


class Queue:
    """
    Queue implementation using a dynamic array.

    Note: dequeue operation is O(n) due to list.pop(0).
    For O(1) dequeue, use collections.deque or LinkedListQueue.

    Examples:
        >>> queue = Queue()
        >>> queue.enqueue(1)
        >>> queue.enqueue(2)
        >>> queue.enqueue(3)
        >>> print(queue.dequeue())
        1
        >>> print(queue.peek())
        2
        >>> print(len(queue))
        2
    """

    def __init__(self):
        """Initialize empty queue."""
        self._items = []

    def __len__(self) -> int:
        """Return the number of elements in the queue."""
        return len(self._items)

    def __iter__(self) -> Iterator[Any]:
        """Iterate from front to rear."""
        return iter(self._items)

    def __str__(self) -> str:
        """String representation of the queue."""
        if not self._items:
            return "Queue([])"
        elements = [str(x) for x in self._items]
        return "Queue([" + ", ".join(elements) + "])"

    def enqueue(self, item: Any) -> None:
        """
        Add an item to the rear of the queue.

        Args:
            item: Item to add
        """
        self._items.append(item)

    def dequeue(self) -> Any:
        """
        Remove and return the front item from the queue.

        Returns:
            Front item

        Raises:
            IndexError: If queue is empty
        """
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def peek(self) -> Any:
        """
        Return the front item without removing it.

        Returns:
            Front item

        Raises:
            IndexError: If queue is empty
        """
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def clear(self) -> None:
        """Remove all elements from the queue."""
        self._items.clear()

    def size(self) -> int:
        """Return the number of elements in the queue."""
        return len(self._items)


class LinkedListQueue:
    """
    Queue implementation using a linked list with O(1) operations.
    """

    def __init__(self):
        """Initialize empty queue."""
        from algorithms.data_structures.linked_list import Node
        self._front: Optional[Node] = None
        self._rear: Optional[Node] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        current = self._front
        while current:
            yield current.data
            current = current.next

    def __str__(self) -> str:
        if not self._front:
            return "LinkedListQueue([])"
        elements = [str(x) for x in self]
        return "LinkedListQueue([" + ", ".join(elements) + "])"

    def enqueue(self, item: Any) -> None:
        """Add an item to the rear of the queue."""
        from algorithms.data_structures.linked_list import Node
        new_node = Node(item)

        if self.is_empty():
            self._front = new_node
            self._rear = new_node
        else:
            self._rear.next = new_node
            self._rear = new_node

        self._size += 1

    def dequeue(self) -> Any:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")

        item = self._front.data
        self._front = self._front.next

        if self._front is None:
            self._rear = None

        self._size -= 1
        return item

    def peek(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._front.data

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size


class CircularQueue:
    """
    Circular queue (ring buffer) implementation with fixed capacity.

    Time Complexity: O(1) for all operations
    Space Complexity: O(k) where k is capacity

    Examples:
        >>> cq = CircularQueue(3)
        >>> cq.enqueue(1)
        >>> cq.enqueue(2)
        >>> cq.enqueue(3)
        >>> cq.is_full()
        True
        >>> cq.dequeue()
        1
        >>> cq.enqueue(4)
        >>> print(cq)
        CircularQueue([2, 3, 4])
    """

    def __init__(self, capacity: int):
        """
        Initialize circular queue with given capacity.

        Args:
            capacity: Maximum number of elements
        """
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._capacity = capacity
        self._items = [None] * capacity
        self._front = 0
        self._rear = -1
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __str__(self) -> str:
        if self.is_empty():
            return "CircularQueue([])"
        elements = []
        for i in range(self._size):
            idx = (self._front + i) % self._capacity
            elements.append(str(self._items[idx]))
        return "CircularQueue([" + ", ".join(elements) + "])"

    def enqueue(self, item: Any) -> bool:
        """
        Add an item to the queue.

        Args:
            item: Item to add

        Returns:
            True if successful, False if queue is full
        """
        if self.is_full():
            return False

        self._rear = (self._rear + 1) % self._capacity
        self._items[self._rear] = item
        self._size += 1
        return True

    def dequeue(self) -> Optional[Any]:
        """
        Remove and return the front item.

        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None

        item = self._items[self._front]
        self._items[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return item

    def peek(self) -> Optional[Any]:
        """Return the front item without removing it."""
        if self.is_empty():
            return None
        return self._items[self._front]

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == self._capacity

    def size(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return self._capacity