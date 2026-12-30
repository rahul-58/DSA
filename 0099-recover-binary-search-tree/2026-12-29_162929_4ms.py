# 99. Recover Binary Search Tree  [Medium]
# Topics: Tree, Depth-First Search, Binary Search Tree, Binary Tree
# Runtime: 4 ms (beats 63.45%) | Memory: 20.2 MB (beats 32.38%)
# Solved in 9 min
# Submitted: 2026-12-29 16:29
# https://leetcode.com/problems/recover-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        # # 1st Approach: Use Inorder Traversal and Sorting to identify
        # # the two incorrectly swapped nodes in the BST.
        # # Inorder traversal of a valid BST produces values in ascending order.
        # # Since exactly two nodes are swapped, the inorder traversal will be
        # # different from the sorted order.
        # # First, perform inorder traversal and store all node values in an array.
        # # Sort the array to obtain the expected inorder sequence.
        # # Compare the original inorder array with the sorted array:
        # # - Find the first mismatching pair of values.
        # # - These two values represent the nodes that need to be swapped.
        # # Perform another inorder traversal to locate the actual nodes.
        # # - Find the first node and update its value with the second value.
        # # - Find the second node and update its value with the first value.
        # # - Use flags to ensure that each node is updated only once.
        # # TC: O(2 * n + n log n)
        # # - First inorder traversal visits all n nodes: O(n).
        # # - Sorting the inorder array takes O(n log n).
        # # - Comparing the original and sorted arrays takes O(n).
        # # - Second inorder traversal visits all n nodes: O(n).
        # # - Overall time complexity: O(n log n).
        # # SC: O(n)
        # # - First array stores all n node values: O(n).
        # # - Sorted array stores all n node values: O(n).
        # # - Recursive call stack takes O(h) space for each traversal.
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes and h = height of the tree.

        # # initialize an array to store node values using inorder traversal
        # ans = []

        # # define a recursive inorder traversal function
        # def inorder(rt):

        #     # return if the current node is None
        #     if not rt:
        #         return

        #     # recursively traverse the left subtree
        #     inorder(rt.left)

        #     # add the current node's value to the array
        #     ans.append(rt.val)

        #     # recursively traverse the right subtree
        #     inorder(rt.right)

        # # perform inorder traversal starting from the root
        # inorder(root)

        # # sort the inorder array to get the expected ascending order
        # res = sorted(ans)

        # # initialize variables to store the two values that need to be swapped
        # up1, up2 = None, None

        # # compare the original inorder array with the sorted array
        # for val1, val2 in zip(ans, res):

        #     # identify the first mismatching pair
        #     if val1 != val2:
        #         up1, up2 = val1, val2
        #         break

        # # initialize flags to track whether each node has been updated
        # swap1, swap2 = False, False

        # # define a recursive inorder traversal function to update node values
        # def inorderUpdate(rt):

        #     nonlocal swap1, swap2

        #     # return if the current node is None
        #     if not rt:
        #         return

        #     # recursively traverse the left subtree
        #     inorderUpdate(rt.left)

        #     # find the first node and replace its value with the second value
        #     if rt.val == up1 and not swap1:
        #         rt.val = up2
        #         swap1 = True

        #     # find the second node and replace its value with the first value
        #     elif rt.val == up2 and not swap2:
        #         rt.val = up1
        #         swap2 = True

        #     # recursively traverse the right subtree
        #     inorderUpdate(rt.right)

        # # perform inorder traversal again to update the two swapped nodes
        # inorderUpdate(root)


        # 2nd Approach: Use Inorder Traversal to identify the two misplaced nodes.
        # Inorder traversal of a valid BST should produce values in ascending order.
        # Since exactly two nodes are swapped, the inorder sequence will contain
        # one or two violations of the sorted order.
        # Maintain three pointers:
        # - prev: Stores the previously visited node.
        # - first: Stores the first misplaced node.
        # - last: Stores the second misplaced node.
        # During inorder traversal:
        # - Compare the previous node's value with the current node's value.
        # - If prev.val > curr.val, a violation is found.
        # - For the first violation, mark prev as first.
        # - For every violation, update last to the current node.
        # After traversal, swap the values of first and last.
        # TC: O(n)
        # - Every node is visited exactly once: O(n).
        # - Each node performs constant-time comparisons: O(1).
        # - Swapping the two values takes O(1).
        # - Overall time complexity: O(n).
        # SC: O(h)
        # - Recursive call stack takes O(h) space.
        # - Only three pointers are used: O(1).
        # - Overall auxiliary space complexity: O(h).
        # where n = total number of nodes and h = height of the tree.

        # Example:
        # Inorder = [3, 25, 7, 8, 10, 15, 20, 5]
        # First violation: (25, 7)
        # - Mark first = 25 and last = 7.
        # Second violation: (20, 5)
        # - Update last = 5.
        # Swap first and last: (25, 5).
        # Correct inorder = [3, 5, 7, 8, 10, 15, 20, 25].

        # initialize pointers to track the previous and misplaced nodes
        prev, first, last = None, None, None

        # define a recursive inorder traversal function
        def inorder(rt):

            nonlocal prev, first, last

            # return if the current node is None
            if not rt:
                return

            # recursively traverse the left subtree
            inorder(rt.left)

            # check if the current node violates the sorted inorder order
            if prev and prev.val > rt.val:

                # for the first violation, mark the previous node as first
                if not first:
                    first = prev

                # update last to the current node for every violation
                last = rt

            # update prev to the current node
            prev = rt

            # recursively traverse the right subtree
            inorder(rt.right)

        # start inorder traversal from the root
        inorder(root)

        # swap the values of the two misplaced nodes
        if first and last:
            first.val, last.val = last.val, first.val
