# 144. Binary Tree Preorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 28.64%)
# Solved in 6 min
# Submitted: 2026-12-29 11:28
# https://leetcode.com/problems/binary-tree-preorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # a pre-order traversal of the binary tree.
        # Visit the root node first.
        # Visit the left subtree after processing the root.
        # Visit the right subtree last.
        # Continue recursively until all nodes have been visited.
        # The resulting traversal follows the Root -> Left -> Right order.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Appending each node's value takes O(1) amortized time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores all n node values: O(n).
        # - Recursive call stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the binary tree.

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the result list to store the pre-order traversal
        res = []

        # define a recursive DFS function to perform pre-order traversal
        def preOrder(rt):

            # return if the current node is None
            if not rt:
                return

            # visit the current root node
            res.append(rt.val)

            # recursively visit the left subtree
            preOrder(rt.left)

            # recursively visit the right subtree
            preOrder(rt.right)

        # start the pre-order traversal from the root node
        preOrder(root)

        # return the pre-order traversal result
        return res
