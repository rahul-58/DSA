# 543. Diameter of Binary Tree  [Easy]
# Topics: Tree, Depth-First Search, Binary Tree, DP on Trees
# Runtime: 5 ms (beats 72.52%) | Memory: 22.2 MB (beats 12.52%)
# Solved in 8 min
# Submitted: 2026-12-29 15:23
# https://leetcode.com/problems/diameter-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # 1st Approach: Use DFS (Depth-First Search) recursively to calculate
        # the height of each subtree and find the maximum diameter.
        # At every node:
        # - Recursively calculate the height of the left subtree.
        # - Recursively calculate the height of the right subtree.
        # - Calculate the diameter passing through the current node
        #   by adding the left and right subtree heights.
        # - Update the maximum diameter if the current diameter is greater.
        # - Return the maximum height by considering the deeper subtree + 1.
        # Continue until all nodes have been processed.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Each node performs constant-time operations: O(1).
        # - Overall time complexity: O(n).
        # SC: O(h)
        # - Recursive call stack takes O(h) space.
        # - Overall auxiliary space complexity: O(h).
        # where n = total number of nodes and h = height of the tree.

        # handle the edge case where the tree is empty
        if not root:
            return 0

        # define a recursive DFS function to calculate subtree heights
        def findLength(rt, mx):

            # return 0 if the current node is None
            if not rt:
                return 0

            # recursively calculate the height of the left subtree
            left = findLength(rt.left, mx)

            # recursively calculate the height of the right subtree
            right = findLength(rt.right, mx)

            # calculate the diameter passing through the current node
            # and update the maximum diameter
            mx[0] = max(mx[0], left + right)

            # return the height of the current subtree
            # by considering the deeper subtree + the current node
            return 1 + max(left, right)

        # initialize the maximum diameter to 0
        mx = [0]

        # start DFS from the root node
        findLength(root, mx)

        # return the maximum diameter found
        return mx[0]
