# 1382. Balance a Binary Search Tree  [Medium]
# Topics: Divide and Conquer, Greedy, Tree, Depth-First Search, Binary Search Tree, Binary Tree
# Runtime: 26 ms (beats 82.56%) | Memory: 26.2 MB (beats 56.48%)
# Solved in 9 min
# Submitted: 2026-12-29 15:15
# https://leetcode.com/problems/balance-a-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:

        # Approach: Use Inorder Traversal followed by Binary Tree Construction.
        # Since inorder traversal of a BST produces values in sorted order,
        # store all node values in an array using inorder traversal.
        # Then construct a height-balanced BST from the sorted array.
        # To construct a balanced BST:
        # - Find the middle element of the current range.
        # - Make the middle element the root of the current subtree.
        # - Recursively construct the left subtree using the left half.
        # - Recursively construct the right subtree using the right half.
        # Choosing the middle element ensures that the left and right subtrees
        # contain approximately equal numbers of nodes.
        # Continue until all elements have been used.
        # TC: O(n)
        # - Inorder traversal visits every node exactly once: O(n).
        # - Constructing the balanced BST processes every element once: O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Array stores all n node values: O(n).
        # - Recursive call stack takes O(log n) during balanced BST construction.
        # - Overall auxiliary space complexity: O(n).
        # where n = total number of nodes in the BST.

        # initialize an array to store node values in sorted order
        arr = []

        # define a recursive inorder traversal function
        def inorder(rt):

            # return if the current node is None
            if not rt:
                return

            # recursively traverse the left subtree
            inorder(rt.left)

            # add the current node's value to the array
            arr.append(rt.val)

            # recursively traverse the right subtree
            inorder(rt.right)

        # perform inorder traversal starting from the root
        inorder(root)

        # define a recursive function to construct a balanced BST
        # using the sorted array and the current start and end indices
        def constructInorderBST(start, end):

            # return None if the current range is empty
            if start > end:
                return None

            # find the middle index of the current range
            mid = (start + end) // 2

            # create a new node using the middle element
            rt = TreeNode(arr[mid])

            # recursively construct the left subtree using the left half
            rt.left = constructInorderBST(start, mid - 1)

            # recursively construct the right subtree using the right half
            rt.right = constructInorderBST(mid + 1, end)

            # return the root of the constructed subtree
            return rt

        # construct the balanced BST using the entire array
        return constructInorderBST(0, len(arr) - 1)
