# 94. Binary Tree Inorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 61.95%)
# Solved in 5 min
# Submitted: 2026-12-29 11:12
# https://leetcode.com/problems/binary-tree-inorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # an in-order traversal of the binary tree.
        # Visit the left subtree first.
        # Visit the root node after traversing the left subtree.
        # Visit the right subtree last.
        # Continue recursively until all nodes have been visited.
        # The resulting traversal follows the Left -> Root -> Right order.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Appending each node's value takes O(1) amortized time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores all n node values: O(n).
        # - Recursive call stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the binary tree.

        # initialize the result list to store the in-order traversal
        res = []

        # handle the edge case where the tree is empty
        if not root:
            return []

        # define a recursive DFS function to perform in-order traversal
        def inOrder(rt):

            # return if the current node is None
            if not rt:
                return

            # recursively visit the left subtree
            inOrder(rt.left)

            # visit the current root node
            res.append(rt.val)

            # recursively visit the right subtree
            inOrder(rt.right)

        # start the in-order traversal from the root node
        inOrder(root)

        # return the in-order traversal result
        return res
