"""
Binary Search Tree

A binary search tree is a binary tree where for each node, all elements in the
left subtree are less than the node, and all elements in the right subtree are greater.

Time Complexity:
    - Insert: O(log n) average, O(n) worst case (unbalanced)
    - Search: O(log n) average, O(n) worst case
    - Delete: O(log n) average, O(n) worst case
    - Traversal: O(n)

Space Complexity: O(n)

Use Cases:
    - Maintaining sorted data with fast operations
    - Implementing sets and maps
    - Database indexing (B-trees are a generalization)
    - Priority queues
    - Syntax trees in compilers
"""

from typing import Any, Iterator, Optional, List


class TreeNode:
    """Node in a binary search tree."""

    def __init__(self, value: Any):
        self.value = value
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

    def __repr__(self) -> str:
        return f"TreeNode({self.value})"


class BinarySearchTree:
    """
    Binary search tree implementation.

    Examples:
        >>> bst = BinarySearchTree()
        >>> bst.insert(5)
        >>> bst.insert(3)
        >>> bst.insert(7)
        >>> bst.insert(2)
        >>> bst.insert(4)
        >>> print(bst.search(4))
        True
        >>> print(bst.inorder_traversal())
        [2, 3, 4, 5, 7]
    """

    def __init__(self):
        """Initialize empty binary search tree."""
        self.root: Optional[TreeNode] = None
        self._size: int = 0

    def __len__(self) -> int:
        """Return the number of nodes in the tree."""
        return self._size

    def __contains__(self, value: Any) -> bool:
        """Check if value exists in the tree."""
        return self.search(value)

    def __iter__(self) -> Iterator[Any]:
        """Iterate over values in-order."""
        return iter(self.inorder_traversal())

    def insert(self, value: Any) -> None:
        """
        Insert a value into the tree.

        Args:
            value: Value to insert
        """
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
        self._size += 1

    def _insert_recursive(self, node: TreeNode, value: Any) -> None:
        """Recursively insert a value."""
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
        # If value equals node.value, do nothing (no duplicates)

    def search(self, value: Any) -> bool:
        """
        Search for a value in the tree.

        Args:
            value: Value to find

        Returns:
            True if value exists, False otherwise
        """
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node: Optional[TreeNode], value: Any) -> bool:
        """Recursively search for a value."""
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    def delete(self, value: Any) -> bool:
        """
        Delete a value from the tree.

        Args:
            value: Value to delete

        Returns:
            True if value was found and deleted, False otherwise
        """
        if not self.search(value):
            return False

        self.root = self._delete_recursive(self.root, value)
        self._size -= 1
        return True

    def _delete_recursive(self, node: Optional[TreeNode], value: Any) -> Optional[TreeNode]:
        """Recursively delete a value."""
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Node with only one child or no child
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            # Node with two children
            # Get inorder successor (smallest in right subtree)
            successor = self._find_min(node.right)
            node.value = successor.value
            node.right = self._delete_recursive(node.right, successor.value)

        return node

    def _find_min(self, node: TreeNode) -> TreeNode:
        """Find the node with the minimum value in a subtree."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def _find_max(self, node: TreeNode) -> TreeNode:
        """Find the node with the maximum value in a subtree."""
        current = node
        while current.right is not None:
            current = current.right
        return current

    def inorder_traversal(self) -> List[Any]:
        """
        Perform in-order traversal (left, root, right).

        Returns:
            List of values in sorted order
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursively traverse in-order."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

    def preorder_traversal(self) -> List[Any]:
        """
        Perform pre-order traversal (root, left, right).

        Returns:
            List of values in pre-order
        """
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursively traverse pre-order."""
        if node:
            result.append(node.value)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)

    def postorder_traversal(self) -> List[Any]:
        """
        Perform post-order traversal (left, right, root).

        Returns:
            List of values in post-order
        """
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursively traverse post-order."""
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.value)

    def level_order_traversal(self) -> List[Any]:
        """
        Perform level-order traversal (BFS).

        Returns:
            List of values level by level
        """
        if self.root is None:
            return []

        result = []
        queue = [self.root]

        while queue:
            node = queue.pop(0)
            result.append(node.value)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return result

    def height(self) -> int:
        """
        Calculate the height of the tree.

        Returns:
            Height of the tree (-1 for empty tree)
        """
        return self._height_recursive(self.root)

    def _height_recursive(self, node: Optional[TreeNode]) -> int:
        """Recursively calculate height."""
        if node is None:
            return -1
        return 1 + max(self._height_recursive(node.left),
                      self._height_recursive(node.right))

    def min_value(self) -> Optional[Any]:
        """Return the minimum value in the tree."""
        if self.root is None:
            return None
        return self._find_min(self.root).value

    def max_value(self) -> Optional[Any]:
        """Return the maximum value in the tree."""
        if self.root is None:
            return None
        return self._find_max(self.root).value

    @property
    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0