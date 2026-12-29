# 865. Smallest Subtree with all the Deepest Nodes  [Medium]
# Topics: Hash Table, Tree, Depth-First Search, Breadth-First Search, Binary Tree, Binary Lifting, Lowest Common Ancestor, DP on Trees
# Runtime: 0 ms (beats 100%) | Memory: 19.4 MB (beats 16.27%)
# Solved in 5 min
# Submitted: 2026-12-29 14:45
# https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def subtreeWithAllDeepest(self, root: TreeNode | None) -> TreeNode | None:
        
        # 1st Approach: Use DFS (Depth-First Search) recursively to find
        # the Lowest Common Ancestor (LCA) of the deepest leaves.
        # For each node, recursively calculate two things:
        # - The LCA of the deepest leaves in its subtree.
        # - The maximum depth of its subtree.
        # Each recursive call returns a tuple containing (LCA, depth).
        # For every node:
        # - Recursively calculate the LCA and depth of the left subtree.
        # - Recursively calculate the LCA and depth of the right subtree.
        # - Calculate the current subtree depth using the maximum of both depths + 1.
        # Compare the depths of the left and right subtrees:
        # - If both depths are equal, the current node is the LCA.
        # - If the left depth is greater, return the LCA from the left subtree.
        # - If the right depth is greater, return the LCA from the right subtree.
        # Continue recursively until the root returns the final LCA.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Each recursive call performs constant-time operations: O(1).
        # - Overall time complexity: O(n).
        # SC: O(h)
        # - Recursive call stack takes O(h) space.
        # - Each recursive call returns a tuple containing two references/values.
        # - Overall auxiliary space complexity: O(h).
        # where n = total number of nodes and h = height of the binary tree.

        # handle the edge case where the tree is empty
        if not root:
            return None

        # define a recursive DFS function to find the LCA and depth
        def dfs(rt):

            # return None as the LCA and depth 0 if the current node is None
            if not rt:
                return (None, 0)

            # recursively find the LCA and depth of the left subtree
            left_lca, left_depth = dfs(rt.left)

            # recursively find the LCA and depth of the right subtree
            right_lca, right_depth = dfs(rt.right)

            # calculate the current subtree depth
            depth = max(left_depth, right_depth) + 1

            # if both left and right subtree depths are equal,
            # the current node is the LCA of the deepest leaves
            if left_depth == right_depth:
                return (rt, depth)

            # return the LCA from the deeper subtree
            # along with the current subtree depth
            return (left_lca if left_depth > right_depth else right_lca), depth

        # start DFS from the root node
        # retrieve the LCA and maximum depth of the entire tree
        lca, tree_depth = dfs(root)

        # return the LCA of the deepest leaves
        return lca
