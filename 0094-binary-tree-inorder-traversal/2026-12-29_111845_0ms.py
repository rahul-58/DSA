# 94. Binary Tree Inorder Traversal  [Easy]
# Topics: Stack, Tree, Depth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 27.8%)
# Solved in 6 min
# Submitted: 2026-12-29 11:18
# https://leetcode.com/problems/binary-tree-inorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        # # 1st Approach: Use DFS (Depth-First Search) recursively to perform
        # # an in-order traversal of the binary tree.
        # # Visit the left subtree first.
        # # Visit the root node after traversing the left subtree.
        # # Visit the right subtree last.
        # # Continue recursively until all nodes have been visited.
        # # The resulting traversal follows the Left -> Root -> Right order.
        # # TC: O(n)
        # # - Every node is visited and processed exactly once: O(n).
        # # - Appending each node's value takes O(1) amortized time.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Result array stores all n node values: O(n).
        # # - Recursive call stack takes O(h) space.
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes and h = height of the binary tree.

        # # initialize the result list to store the in-order traversal
        # res = []

        # # handle the edge case where the tree is empty
        # if not root:
        #     return []

        # # define a recursive DFS function to perform in-order traversal
        # def inOrder(rt):

        #     # return if the current node is None
        #     if not rt:
        #         return

        #     # recursively visit the left subtree
        #     inOrder(rt.left)

        #     # visit the current root node
        #     res.append(rt.val)

        #     # recursively visit the right subtree
        #     inOrder(rt.right)

        # # start the in-order traversal from the root node
        # inOrder(root)

        # # return the in-order traversal result
        # return res


        # 2nd Approach: Use Iterative DFS (Depth-First Search) with a Stack
        # to perform an in-order traversal of the binary tree.
        # Initialize an empty stack to keep track of nodes.
        # Start traversing from the root node.
        # Continue while the stack is not empty or the current node exists.
        # First, traverse as far left as possible:
        # - Push the current node onto the stack.
        # - Move to its left child.
        # Once the leftmost node is reached:
        # - Pop the top node from the stack.
        # - Add its value to the result.
        # - Move to its right child.
        # Repeat the process to traverse the remaining nodes.
        # The resulting traversal follows the Left -> Root -> Right order.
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

        # initialize the result list to store the in-order traversal
        res = []

        # initialize an empty stack to keep track of nodes
        st = []

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the current node with the root
        curr = root

        # perform iterative in-order traversal
        while st or curr:

            # traverse as far left as possible
            while curr:

                # push the current node onto the stack
                st.append(curr)

                # move to the left child
                curr = curr.left

            # remove the top node from the stack
            curr = st.pop()

            # add the current node's value to the result
            res.append(curr.val)

            # move to the right subtree
            curr = curr.right

        # return the in-order traversal result
        return res
