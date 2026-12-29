# 235. Lowest Common Ancestor of a Binary Search Tree  [Medium]
# Topics: Tree, Depth-First Search, Binary Search Tree, Binary Tree, Binary Lifting, Lowest Common Ancestor
# Runtime: 70 ms (beats 31.82%) | Memory: 21.7 MB (beats 88.05%)
# Solved in 2 min
# Submitted: 2026-12-29 14:33
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        # 1st Approach: Use BST properties recursively to find the Lowest Common Ancestor.
        # In a Binary Search Tree (BST):
        # - All nodes in the left subtree have values smaller than the root.
        # - All nodes in the right subtree have values greater than the root.
        # Start traversing from the root node.
        # Compare the current node's value with p and q:
        # - If both p and q are smaller than the current node, explore the left subtree.
        # - If both p and q are greater than the current node, explore the right subtree.
        # - Otherwise, the current node is the split point and is the LCA.
        # The split point occurs when p and q are on different sides of the current node
        # or one of them is equal to the current node.
        # TC: O(h)
        # - In the worst case, we traverse from the root to a leaf: O(h).
        # - Each node comparison takes O(1).
        # - Overall time complexity: O(h).
        # SC: O(h)
        # - Recursive call stack takes O(h) space in the worst case.
        # - Overall space complexity: O(h).
        # where h = height of the binary search tree.
        # Best case: O(1) when the root itself is the LCA.
        # Worst case: O(n) for a skewed BST.

        # handle the edge case where the current node is None
        if not root:
            return None

        # store the current node's value
        curr = root.val

        # explore the left subtree if both p and q are smaller than the current node
        if curr > p.val and curr > q.val:
            return self.lowestCommonAncestor(root.left, p, q)

        # explore the right subtree if both p and q are greater than the current node
        if curr < p.val and curr < q.val:
            return self.lowestCommonAncestor(root.right, p, q)

        # return the current node because it is the split point and the LCA
        return root
