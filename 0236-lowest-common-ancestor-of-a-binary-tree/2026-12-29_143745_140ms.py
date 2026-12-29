# 236. Lowest Common Ancestor of a Binary Tree  [Medium]
# Topics: Tree, Depth-First Search, Binary Tree, Binary Lifting, Lowest Common Ancestor
# Runtime: 140 ms (beats 63.5%) | Memory: 50.6 MB (beats 56.43%)
# Solved in 3 min
# Submitted: 2026-12-29 14:37
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        # 2nd Approach: Use DFS (Depth-First Search) recursively to find
        # the Lowest Common Ancestor (LCA) of two nodes in a binary tree.
        # Unlike the BST approach, this approach works for a general binary tree.
        # Start traversing from the root node.
        # For each node:
        # - If the current node is None, return None.
        # - If the current node is p or q, return the current node.
        # - Recursively search for p in the left subtree.
        # - Recursively search for q in the right subtree.
        # After exploring both subtrees:
        # - If both left and right return non-null nodes, the current node
        #   is the LCA because p and q are found in different subtrees.
        # - If only one side returns a non-null node, propagate that node upward.
        # - If both sides return None, return None.
        # TC: O(n)
        # - Every node is visited and processed at most once: O(n).
        # - Each recursive call performs constant-time operations: O(1).
        # - Overall time complexity: O(n).
        # SC: O(h)
        # - Recursive call stack takes O(h) space.
        # - Overall auxiliary space complexity: O(h).
        # where n = total number of nodes and h = height of the binary tree.

        # handle the base case where the current node is None or matches p or q
        if not root or root == p or root == q:
            return root

        # recursively search for p and q in the left and right subtrees
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # if both left and right return non-null nodes, the current root is the LCA
        if left and right:
            return root

        # if only one side returns a non-null node, return that node
        # otherwise, return None
        return left if left else right
