# 144. Binary Tree Preorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 28.64%)
# Solved in 3 min
# Submitted: 2026-12-29 11:32
# https://leetcode.com/problems/binary-tree-preorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        # # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # # a pre-order traversal of the binary tree.
        # # Visit the root node first.
        # # Visit the left subtree after processing the root.
        # # Visit the right subtree last.
        # # Continue recursively until all nodes have been visited.
        # # The resulting traversal follows the Root -> Left -> Right order.
        # # TC: O(n)
        # # - Every node is visited and processed exactly once: O(n).
        # # - Appending each node's value takes O(1) amortized time.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Result array stores all n node values: O(n).
        # # - Recursive call stack takes O(h) space.
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes and h = height of the binary tree.

        # # handle the edge case where the tree is empty
        # if not root:
        #     return []

        # # initialize the result list to store the pre-order traversal
        # res = []

        # # define a recursive DFS function to perform pre-order traversal
        # def preOrder(rt):

        #     # return if the current node is None
        #     if not rt:
        #         return

        #     # visit the current root node
        #     res.append(rt.val)

        #     # recursively visit the left subtree
        #     preOrder(rt.left)

        #     # recursively visit the right subtree
        #     preOrder(rt.right)

        # # start the pre-order traversal from the root node
        # preOrder(root)

        # # return the pre-order traversal result
        # return res


        # 2nd Approach: Use Iterative DFS (Depth-First Search) with a Stack
        # to perform a pre-order traversal of the binary tree.
        # Initialize a stack with the root node.
        # Process nodes until the stack becomes empty.
        # For each node:
        # - Remove the top node from the stack.
        # - Add its value to the result.
        # - Push its right child onto the stack if it exists.
        # - Push its left child onto the stack if it exists.
        # Push the right child first so that the left child is processed first.
        # This is because a stack follows the Last In, First Out (LIFO) order.
        # The resulting traversal follows the Root -> Left -> Right order.
        # TC: O(n)
        # - Every node is pushed onto the stack exactly once: O(n).
        # - Every node is popped from the stack exactly once: O(n).
        # - Every node is processed exactly once: O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Stack can store up to O(n) nodes in the worst case.
        # - Result array stores all n node values: O(n).
        # - Overall space complexity: O(n).
        # where n = total number of nodes in the binary tree.

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the result list to store the pre-order traversal
        res = []

        # initialize the stack with the root node
        stack = [root]

        # perform iterative pre-order traversal until the stack becomes empty
        while stack:

            # remove the top node from the stack
            node = stack.pop()

            # add the current node's value to the result
            res.append(node.val)

            # push the right child onto the stack if it exists
            if node.right:
                stack.append(node.right)

            # push the left child onto the stack if it exists
            if node.left:
                stack.append(node.left)

        # return the pre-order traversal result
        return res
