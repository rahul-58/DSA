# 701. Insert into a Binary Search Tree  [Medium]
# Topics: Tree, Binary Search Tree, Binary Tree
# Runtime: 1 ms (beats 80.57%) | Memory: 20.9 MB (beats 90.75%)
# Solved in 3 min
# Submitted: 2026-12-29 15:30
# https://leetcode.com/problems/insert-into-a-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:

        # 1st Approach: Use DFS (Depth-First Search) recursively to insert
        # a new node into the Binary Search Tree (BST).
        # Since it is a BST:
        # - All values in the left subtree are smaller than the current node.
        # - All values in the right subtree are greater than the current node.
        # Start traversing from the root node.
        # Compare the given value with the current node's value:
        # - If val is smaller, recursively explore the left subtree.
        # - If val is greater, recursively explore the right subtree.
        # Continue until an empty position (None) is found.
        # Create a new node at that position.
        # Connect the newly inserted node to its parent.
        # Return the root of the BST.
        # TC: Average Case: O(log n)
        # - For a balanced BST, we traverse approximately the height of the tree: O(log n).
        # Worst Case: O(n)
        # - For a skewed BST, we may traverse all n nodes: O(n).
        # SC: Average Case: O(log n)
        # - Recursive call stack takes O(log n) space for a balanced BST.
        # Worst Case: O(n)
        # - Recursive call stack takes O(n) space for a skewed BST.
        # where n = total number of nodes in the BST.

        # create a new node when an empty position is found
        if not root:
            return TreeNode(val)

        # explore the left subtree if val is smaller than the current node
        if root.val > val:
            root.left = self.insertIntoBST(root.left, val)

        # explore the right subtree if val is greater than the current node
        elif root.val < val:
            root.right = self.insertIntoBST(root.right, val)

        # return the current root after insertion
        return root
