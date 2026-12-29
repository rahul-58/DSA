# 145. Binary Tree Postorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 28.25%)
# Solved in 4 min
# Submitted: 2026-12-29 11:39
# https://leetcode.com/problems/binary-tree-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:

        # # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # # a post-order traversal of the binary tree.
        # # Visit the left subtree first.
        # # Visit the right subtree after completely exploring the left subtree.
        # # Visit the root node last, after both subtrees have been explored.
        # # Continue recursively until all nodes have been visited.
        # # The resulting traversal follows the Left -> Right -> Root order.
        # # TC: O(n)
        # # - Every node is visited and processed exactly once: O(n).
        # # - Appending each node's value takes O(1) amortized time.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Result array stores all n node values: O(n).
        # # - Recursive call stack takes O(h) space.
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes and h = height of the binary tree.

        # # initialize the result list to store the post-order traversal
        # res = []

        # # handle the edge case where the tree is empty
        # if not root:
        #     return []

        # # define a recursive DFS function to perform post-order traversal
        # def post(node):

        #     # return if the current node is None
        #     if not node:
        #         return

        #     # recursively visit the left subtree
        #     post(node.left)

        #     # recursively visit the right subtree
        #     post(node.right)

        #     # visit the current root node after both subtrees
        #     res.append(node.val)

        # # start the post-order traversal from the root node
        # post(root)

        # # return the post-order traversal result
        # return res


        # 2nd Approach: Use Iterative DFS (Depth-First Search) with a Stack
        # to perform a post-order traversal of the binary tree.
        # Instead of directly processing nodes in postorder
        # (Left -> Right -> Root), process them in the reverse order:
        # Root -> Right -> Left.
        # Initialize a stack with the root node.
        # Process nodes until the stack becomes empty.
        # For each node:
        # - Remove the top node from the stack.
        # - Add its value to the result.
        # - Push its left child onto the stack if it exists.
        # - Push its right child onto the stack if it exists.
        # Push the left child first so that the right child is processed first.
        # This is because a stack follows the Last In, First Out (LIFO) order.
        # Finally, reverse the result to obtain the post-order traversal:
        # Left -> Right -> Root.
        # TC: O(n)
        # - Every node is pushed onto the stack exactly once: O(n).
        # - Every node is popped from the stack exactly once: O(n).
        # - Every node is processed exactly once: O(n).
        # - Reversing the result takes O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Stack can store up to O(n) nodes in the worst case.
        # - Result array stores all n node values: O(n).
        # - Overall space complexity: O(n).
        # where n = total number of nodes in the binary tree.

        # initialize the result list to store the post-order traversal
        res = []

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the stack with the root node
        stack = [root]

        # perform iterative traversal until the stack becomes empty
        while stack:

            # remove the top node from the stack
            curr = stack.pop()

            # add the current node's value to the result
            res.append(curr.val)

            # push the left child onto the stack if it exists
            if curr.left:
                stack.append(curr.left)

            # push the right child onto the stack if it exists
            if curr.right:
                stack.append(curr.right)

        # reverse the result to get Left -> Right -> Root order
        res.reverse()

        # return the post-order traversal result
        return res
