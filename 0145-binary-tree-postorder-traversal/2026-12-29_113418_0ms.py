# 145. Binary Tree Postorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 28.25%)
# Solved in 2 min
# Submitted: 2026-12-29 11:34
# https://leetcode.com/problems/binary-tree-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:

        # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # a post-order traversal of the binary tree.
        # Visit the left subtree first.
        # Visit the right subtree after completely exploring the left subtree.
        # Visit the root node last, after both subtrees have been explored.
        # Continue recursively until all nodes have been visited.
        # The resulting traversal follows the Left -> Right -> Root order.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Appending each node's value takes O(1) amortized time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores all n node values: O(n).
        # - Recursive call stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the binary tree.

        # initialize the result list to store the post-order traversal
        res = []

        # handle the edge case where the tree is empty
        if not root:
            return []

        # define a recursive DFS function to perform post-order traversal
        def post(node):

            # return if the current node is None
            if not node:
                return

            # recursively visit the left subtree
            post(node.left)

            # recursively visit the right subtree
            post(node.right)

            # visit the current root node after both subtrees
            res.append(node.val)

        # start the post-order traversal from the root node
        post(root)

        # return the post-order traversal result
        return res
