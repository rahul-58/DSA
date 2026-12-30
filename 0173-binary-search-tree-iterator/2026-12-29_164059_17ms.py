# 173. Binary Search Tree Iterator  [Medium]
# Topics: Stack, Tree, Design, Binary Search Tree, Binary Tree, Iterator
# Runtime: 17 ms (beats 84.79%) | Memory: 25.4 MB (beats 58.91%)
# Solved in 3 min
# Submitted: 2026-12-29 16:40
# https://leetcode.com/problems/binary-search-tree-iterator/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class BSTIterator:

#     def __init__(self, root: Optional[TreeNode]):

#         # 1st Approach: Use Inorder Traversal and an Array to implement
#         # the BST Iterator.
#         # Inorder traversal of a BST produces values in ascending order.
#         # Perform inorder traversal during initialization and store all
#         # node values in an array.
#         # Maintain a pointer to track the next element to be returned.
#         # For every next() call:
#         # - Increment the pointer.
#         # - Return the element at the current pointer.
#         # For every hasNext() call:
#         # - Check whether the pointer is within the array boundaries.
#         # - Return True if another element exists, otherwise False.
#         # TC:
#         # - Initialization: O(n), as every node is visited once.
#         # - next(): O(1), as we access an array element directly.
#         # - hasNext(): O(1), as we perform a constant-time comparison.
#         # SC: O(n)
#         # - Array stores all n node values: O(n).
#         # - Stack used during inorder traversal takes O(h) space.
#         # - Overall space complexity: O(n).
#         # where n = total number of nodes and h = height of the tree.

#         # initialize the pointer to -1 because no next() call has been made yet
#         self.ptr = -1

#         # initialize a stack to perform iterative inorder traversal
#         st = []

#         # initialize an array to store the inorder traversal
#         self.res = []

#         # initialize curr with the root node
#         curr = root

#         # perform iterative inorder traversal
#         while st or curr:

#             # move to the leftmost node while storing nodes in the stack
#             while curr:
#                 st.append(curr)

#                 # move to the left child
#                 curr = curr.left

#             # remove the top node from the stack
#             curr = st.pop()

#             # add the current node's value to the inorder result
#             self.res.append(curr.val)

#             # move to the right subtree
#             curr = curr.right

#     def next(self) -> int:

#         # increment the pointer to access the next inorder element
#         self.ptr += 1

#         # return the element at the current pointer
#         return self.res[self.ptr]

#     def hasNext(self) -> bool:

#         # check whether another element exists in the inorder array
#         return self.ptr < len(self.res) - 1


# class BSTIterator:

#     def __init__(self, root: Optional[TreeNode]):

#         # 2nd Approach: Use an Iterative Inorder Traversal with a Stack.
#         # Instead of storing the entire inorder traversal, maintain a stack.
#         # Initially, push all nodes along the leftmost path starting from root.
#         # For every next() call:
#         # - Pop the top node from the stack.
#         # - Store its value.
#         # - If the node has a right child, push all nodes along the
#         #   leftmost path of its right subtree.
#         # - Return the popped node's value.
#         # For every hasNext() call:
#         # - Check whether the stack is non-empty.
#         # - Return True if nodes remain, otherwise False.
#         # TC:
#         # - Initialization: O(h).
#         # - next(): O(1) amortized, O(h) worst case.
#         # - hasNext(): O(1).
#         # SC: O(h), where h is the height of the BST.

#         # initialize a stack to store nodes along the leftmost path
#         self.st = []

#         # push all nodes along the leftmost path starting from root
#         self.pushLeft(root)

#     # push all nodes along the leftmost path into the stack
#     def pushLeft(self, node):

#         while node:

#             # push the current node onto the stack
#             self.st.append(node)

#             # move to the left child
#             node = node.left

#     def next(self) -> int:

#         # remove the smallest available node from the stack
#         curr = self.st.pop()

#         # store the current node's value
#         val = curr.val

#         # if the current node has a right subtree,
#         # push all nodes along its leftmost path
#         if curr.right:
#             self.pushLeft(curr.right)

#         # return the next smallest element
#         return val

#     def hasNext(self) -> bool:

#         # return True if the stack contains remaining nodes
#         return len(self.st) > 0


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):

        # 3rd Approach: Use Recursive Inorder Traversal.
        # Inorder traversal of a BST produces values in ascending order.
        # Recursively traverse the left subtree, visit the current node,
        # and then recursively traverse the right subtree.
        # Store all node values in an array during initialization.
        # Maintain a pointer to track the next element.
        # For every next() call, increment the pointer and return the element.
        # For every hasNext() call, check whether another element exists.
        # TC:
        # - Initialization: O(n), every node is visited once.
        # - next(): O(1).
        # - hasNext(): O(1).
        # SC: O(n)
        # - Result array stores n node values: O(n).
        # - Recursion stack takes O(h) space.
        # where n = total number of nodes and h = height of the tree.

        # initialize the pointer
        self.ptr = -1

        # initialize the result array
        self.res = []

        # define a recursive inorder traversal function
        def inorder(root):

            # return if the current node is None
            if not root:
                return

            # recursively traverse the left subtree
            inorder(root.left)

            # store the current node's value
            self.res.append(root.val)

            # recursively traverse the right subtree
            inorder(root.right)

        # perform inorder traversal starting from root
        inorder(root)

    def next(self) -> int:

        # increment the pointer to access the next element
        self.ptr += 1

        # return the next smallest element
        return self.res[self.ptr]

    def hasNext(self) -> bool:

        # check whether another element exists
        return self.ptr < len(self.res) - 1

# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
