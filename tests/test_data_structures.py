"""Tests for data structures."""

import pytest
from algorithms.data_structures.array_list import ArrayList
from algorithms.data_structures.linked_list import LinkedList, DoublyLinkedList
from algorithms.data_structures.stack import Stack, LinkedListStack
from algorithms.data_structures.queue import Queue, LinkedListQueue, CircularQueue
from algorithms.data_structures.hash_table import HashTable
from algorithms.data_structures.binary_tree import BinarySearchTree


class TestArrayList:
    """Test cases for ArrayList."""

    def test_append_and_get(self):
        arr = ArrayList()
        arr.append(1)
        arr.append(2)
        arr.append(3)

        assert len(arr) == 3
        assert arr[0] == 1
        assert arr[1] == 2
        assert arr[2] == 3

    def test_insert(self):
        arr = ArrayList()
        arr.append(1)
        arr.append(3)
        arr.insert(1, 2)

        assert len(arr) == 3
        assert arr[1] == 2

    def test_remove(self):
        arr = ArrayList()
        arr.append(1)
        arr.append(2)
        arr.append(3)

        removed = arr.remove(1)
        assert removed == 2
        assert len(arr) == 2
        assert arr[0] == 1
        assert arr[1] == 3

    def test_pop(self):
        arr = ArrayList()
        arr.append(1)
        arr.append(2)

        assert arr.pop() == 2
        assert arr.pop() == 1
        assert arr.is_empty()

    def test_index_out_of_bounds(self):
        arr = ArrayList()
        arr.append(1)

        with pytest.raises(IndexError):
            _ = arr[1]

        with pytest.raises(IndexError):
            arr.insert(2, 3)

    def test_resize(self):
        arr = ArrayList(initial_capacity=2)
        assert arr.capacity == 2

        arr.append(1)
        arr.append(2)
        arr.append(3)

        assert arr.capacity >= 3
        assert len(arr) == 3


class TestLinkedList:
    """Test cases for LinkedList."""

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)

        assert len(ll) == 3
        assert ll[0] == 1
        assert ll[1] == 2
        assert ll[2] == 3

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)

        assert len(ll) == 3
        assert ll[0] == 1
        assert ll[1] == 2
        assert ll[2] == 3

    def test_insert(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert(1, 2)

        assert len(ll) == 3
        assert ll[1] == 2

    def test_remove(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)

        removed = ll.remove(1)
        assert removed == 2
        assert len(ll) == 2
        assert ll[0] == 1
        assert ll[1] == 3

    def test_remove_value(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)

        assert ll.remove_value(2) is True
        assert ll.remove_value(5) is False
        assert len(ll) == 2

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)

        ll.reverse()
        assert ll[0] == 3
        assert ll[1] == 2
        assert ll[2] == 1

    def test_iteration(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)

        elements = list(ll)
        assert elements == [1, 2, 3]


class TestStack:
    """Test cases for Stack."""

    @pytest.mark.parametrize("stack_class", [Stack, LinkedListStack])
    def test_push_pop(self, stack_class):
        stack = stack_class()
        stack.push(1)
        stack.push(2)
        stack.push(3)

        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
        assert stack.is_empty()

    @pytest.mark.parametrize("stack_class", [Stack, LinkedListStack])
    def test_peek(self, stack_class):
        stack = stack_class()
        stack.push(1)
        stack.push(2)

        assert stack.peek() == 2
        assert len(stack) == 2

    @pytest.mark.parametrize("stack_class", [Stack, LinkedListStack])
    def test_pop_empty(self, stack_class):
        stack = stack_class()
        with pytest.raises(IndexError):
            stack.pop()


class TestQueue:
    """Test cases for Queue."""

    def test_enqueue_dequeue(self):
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)

        assert queue.dequeue() == 1
        assert queue.dequeue() == 2
        assert queue.dequeue() == 3
        assert queue.is_empty()

    def test_peek(self):
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)

        assert queue.peek() == 1
        assert len(queue) == 2

    def test_linked_list_queue(self):
        queue = LinkedListQueue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)

        assert queue.dequeue() == 1
        assert queue.dequeue() == 2
        assert queue.dequeue() == 3

    def test_circular_queue(self):
        cq = CircularQueue(3)

        assert cq.enqueue(1) is True
        assert cq.enqueue(2) is True
        assert cq.enqueue(3) is True
        assert cq.enqueue(4) is False  # Full

        assert cq.dequeue() == 1
        assert cq.enqueue(4) is True
        assert cq.peek() == 2

        assert cq.is_full() is True


class TestHashTable:
    """Test cases for HashTable."""

    def test_put_get(self):
        ht = HashTable()
        ht.put("name", "Alice")
        ht.put("age", 30)

        assert ht.get("name") == "Alice"
        assert ht.get("age") == 30
        assert ht.get("missing") is None

    def test_bracket_notation(self):
        ht = HashTable()
        ht["name"] = "Bob"
        ht["age"] = 25

        assert ht["name"] == "Bob"
        assert ht["age"] == 25

        del ht["age"]
        assert "age" not in ht

    def test_update(self):
        ht = HashTable()
        ht.put("key", "value1")
        ht.put("key", "value2")

        assert ht.get("key") == "value2"
        assert len(ht) == 1

    def test_remove(self):
        ht = HashTable()
        ht.put("a", 1)
        ht.put("b", 2)

        assert ht.remove("a") is True
        assert ht.remove("c") is False
        assert len(ht) == 1

    def test_resize(self):
        ht = HashTable(initial_capacity=4)

        for i in range(100):
            ht.put(f"key{i}", i)

        assert len(ht) == 100
        assert ht.get("key99") == 99


class TestBinarySearchTree:
    """Test cases for BinarySearchTree."""

    def test_insert_search(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        bst.insert(2)
        bst.insert(4)

        assert bst.search(5) is True
        assert bst.search(3) is True
        assert bst.search(10) is False
        assert len(bst) == 5

    def test_traversals(self):
        bst = BinarySearchTree()
        values = [5, 3, 7, 2, 4, 6, 8]
        for v in values:
            bst.insert(v)

        assert bst.inorder_traversal() == [2, 3, 4, 5, 6, 7, 8]
        assert bst.preorder_traversal() == [5, 3, 2, 4, 7, 6, 8]
        assert bst.postorder_traversal() == [2, 4, 3, 6, 8, 7, 5]

    def test_min_max(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)

        assert bst.min_value() == 3
        assert bst.max_value() == 7

    def test_delete(self):
        bst = BinarySearchTree()
        for v in [5, 3, 7, 2, 4]:
            bst.insert(v)

        assert bst.delete(3) is True
        assert bst.search(3) is False
        assert len(bst) == 4
        assert bst.inorder_traversal() == [2, 4, 5, 7]

    def test_height(self):
        bst = BinarySearchTree()
        assert bst.height() == -1

        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        bst.insert(2)

        assert bst.height() == 2