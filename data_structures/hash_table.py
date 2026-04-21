"""
Hash Table (Dictionary)

A hash table is a data structure that maps keys to values using a hash function.
This implementation uses separate chaining with linked lists for collision resolution.

Time Complexity:
    - Insert: O(1) average, O(n) worst case
    - Delete: O(1) average, O(n) worst case
    - Search: O(1) average, O(n) worst case

Space Complexity: O(n)

Use Cases:
    - Fast key-value lookups
    - Caching and memoization
    - Database indexing
    - Symbol tables in compilers
    - Removing duplicates from a collection
"""

from typing import Any, Iterator, Optional, Tuple


class HashTableEntry:
    """Entry in the hash table."""

    def __init__(self, key: Any, value: Any):
        self.key = key
        self.value = value
        self.next: Optional['HashTableEntry'] = None


class HashTable:
    """
    Hash table implementation with separate chaining.

    Examples:
        >>> ht = HashTable()
        >>> ht.put("name", "Alice")
        >>> ht.put("age", 30)
        >>> print(ht.get("name"))
        Alice
        >>> print(len(ht))
        2
        >>> ht.remove("age")
        >>> print("age" in ht)
        False
    """

    def __init__(self, initial_capacity: int = 16, load_factor: float = 0.75):
        """
        Initialize empty hash table.

        Args:
            initial_capacity: Initial number of buckets
            load_factor: Threshold for resizing
        """
        self._capacity = initial_capacity
        self._load_factor = load_factor
        self._size = 0
        self._buckets: list[Optional[HashTableEntry]] = [None] * initial_capacity

    def __len__(self) -> int:
        """Return the number of key-value pairs."""
        return self._size

    def __contains__(self, key: Any) -> bool:
        """Check if key exists in the table."""
        return self.get(key) is not None

    def __getitem__(self, key: Any) -> Any:
        """
        Get value by key using bracket notation.

        Raises:
            KeyError: If key doesn't exist
        """
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value

    def __setitem__(self, key: Any, value: Any) -> None:
        """Set value by key using bracket notation."""
        self.put(key, value)

    def __delitem__(self, key: Any) -> None:
        """Delete key using bracket notation."""
        if not self.remove(key):
            raise KeyError(key)

    def __iter__(self) -> Iterator[Any]:
        """Iterate over keys."""
        for bucket in self._buckets:
            current = bucket
            while current:
                yield current.key
                current = current.next

    def __str__(self) -> str:
        """String representation of the hash table."""
        pairs = []
        for key in self:
            value = self.get(key)
            pairs.append(f"{repr(key)}: {repr(value)}")
        return "{" + ", ".join(pairs) + "}"

    def _hash(self, key: Any) -> int:
        """
        Compute hash for a key.

        Args:
            key: Key to hash

        Returns:
            Bucket index
        """
        return hash(key) % self._capacity

    def put(self, key: Any, value: Any) -> None:
        """
        Insert or update a key-value pair.

        Args:
            key: Key to insert
            value: Value to associate with key
        """
        if self._size >= self._capacity * self._load_factor:
            self._resize(self._capacity * 2)

        index = self._hash(key)
        entry = self._buckets[index]

        # Check if key already exists
        current = entry
        while current:
            if current.key == key:
                current.value = value
                return
            current = current.next

        # Insert new entry at the beginning of the chain
        new_entry = HashTableEntry(key, value)
        new_entry.next = entry
        self._buckets[index] = new_entry
        self._size += 1

    def get(self, key: Any) -> Optional[Any]:
        """
        Retrieve value by key.

        Args:
            key: Key to look up

        Returns:
            Associated value or None if key doesn't exist
        """
        index = self._hash(key)
        current = self._buckets[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next

        return None

    def remove(self, key: Any) -> bool:
        """
        Remove a key-value pair.

        Args:
            key: Key to remove

        Returns:
            True if key was found and removed, False otherwise
        """
        index = self._hash(key)
        current = self._buckets[index]
        prev = None

        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self._buckets[index] = current.next
                self._size -= 1

                # Shrink if necessary
                if self._size < self._capacity // 4 and self._capacity > 16:
                    self._resize(self._capacity // 2)

                return True
            prev = current
            current = current.next

        return False

    def _resize(self, new_capacity: int) -> None:
        """Resize the hash table to new capacity."""
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._size = 0
        self._buckets = [None] * new_capacity

        for entry in old_buckets:
            current = entry
            while current:
                self.put(current.key, current.value)
                current = current.next

    def keys(self) -> list:
        """Return all keys in the table."""
        return list(iter(self))

    def values(self) -> list:
        """Return all values in the table."""
        return [self.get(key) for key in self]

    def items(self) -> list:
        """Return all key-value pairs."""
        return [(key, self.get(key)) for key in self]

    def clear(self) -> None:
        """Remove all entries."""
        self._buckets = [None] * self._capacity
        self._size = 0

    @property
    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0