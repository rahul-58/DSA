# 98. Validate Binary Search Tree  [Medium]
# Topics: Tree, Depth-First Search, Binary Search Tree, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 21.1 MB (beats 20.55%)
# Solved in 2 min
# Submitted: 2026-12-29 15:32
# https://leetcode.com/problems/validate-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    # 1st Approach: Use DFS (Depth-First Search) recursively with minimum
    # and maximum bounds to validate the Binary Search Tree (BST).
    # Initially, the valid range for every node is (-infinity, +infinity).
    # For each node:
    # - Check whether its value lies strictly within the given range.
    # - If not, the tree is not a valid BST.
    # - Recursively validate the left subtree by updating the maximum bound
    #   to the current node's value.
    # - Recursively validate the right subtree by updating the minimum bound
    #   to the current node's value.
    # A BST is valid only if both left and right subtrees are valid.
    # Continue until all nodes have been processed.
    # TC: O(n)
    # - Every node is visited and validated exactly once: O(n).
    # - Each node performs constant-time comparisons: O(1).
    # - Overall time complexity: O(n).
    # SC: O(h)
    # - Recursive call stack takes O(h) space.
    # - Overall auxiliary space complexity: O(h).
    # where n = total number of nodes and h = height of the tree.

    # define a recursive function to validate the BST using minimum and maximum bounds
    def validBST(self, root, mi, ma):

        # return True if the current node is None
        if not root:
            return True

        # return False if the current node violates the allowed range
        # duplicate values are not allowed in a valid BST
        if root.val >= ma or root.val <= mi:
            return False

        # recursively validate the left subtree
        # update the maximum bound to the current node's value
        left = self.validBST(root.left, mi, root.val)

        # recursively validate the right subtree
        # update the minimum bound to the current node's value
        right = self.validBST(root.right, root.val, ma)

        # return True only if both left and right subtrees are valid
        return left and right

    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # initialize the minimum and maximum bounds with negative and positive infinity
        mi = float('-inf')
        ma = float('inf')

        # start validating the BST from the root node
        return self.validBST(root, mi, ma)
