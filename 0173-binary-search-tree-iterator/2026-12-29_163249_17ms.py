# 173. Binary Search Tree Iterator  [Medium]
# Topics: Stack, Tree, Design, Binary Search Tree, Binary Tree, Iterator
# Runtime: 17 ms (beats 84.79%) | Memory: 25.4 MB (beats 82.9%)
# Solved in 3 min
# Submitted: 2026-12-29 16:32
# https://leetcode.com/problems/binary-search-tree-iterator/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):

        # 1st Approach: Use Inorder Traversal and an Array to implement
        # the BST Iterator.
        # Inorder traversal of a BST produces values in ascending order.
        # Perform inorder traversal during initialization and store all
        # node values in an array.
        # Maintain a pointer to track the next element to be returned.
        # For every next() call:
        # - Increment the pointer.
        # - Return the element at the current pointer.
        # For every hasNext() call:
        # - Check whether the pointer is within the array boundaries.
        # - Return True if another element exists, otherwise False.
        # TC:
        # - Initialization: O(n), as every node is visited once.
        # - next(): O(1), as we access an array element directly.
        # - hasNext(): O(1), as we perform a constant-time comparison.
        # SC: O(n)
        # - Array stores all n node values: O(n).
        # - Stack used during inorder traversal takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the tree.

        # initialize the pointer to -1 because no next() call has been made yet
        self.ptr = -1

        # initialize a stack to perform iterative inorder traversal
        st = []

        # initialize an array to store the inorder traversal
        self.res = []

        # initialize curr with the root node
        curr = root

        # perform iterative inorder traversal
        while st or curr:

            # move to the leftmost node while storing nodes in the stack
            while curr:
                st.append(curr)

                # move to the left child
                curr = curr.left

            # remove the top node from the stack
            curr = st.pop()

            # add the current node's value to the inorder result
            self.res.append(curr.val)

            # move to the right subtree
            curr = curr.right

    def next(self) -> int:

        # increment the pointer to access the next inorder element
        self.ptr += 1

        # return the element at the current pointer
        return self.res[self.ptr]

    def hasNext(self) -> bool:

        # check whether another element exists in the inorder array
        return self.ptr < len(self.res) - 1

# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
