# 102. Binary Tree Level Order Traversal  [Medium]
# Topics: Tree, Breadth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.9 MB (beats 54.56%)
# Solved in 6 min
# Submitted: 2026-12-28 21:54
# https://leetcode.com/problems/binary-tree-level-order-traversal/

from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        # # 1st Approach: Use BFS (Breadth-First Search) with a Queue
        # # to traverse the binary tree level by level.
        # # Initialize a queue with the root node.
        # # Process all nodes belonging to the current level before moving
        # # to the next level.
        # # At the beginning of every iteration, calculate the number of nodes
        # # currently present in the queue.
        # # These nodes belong to the same level.
        # # Process exactly these nodes:
        # # - Remove the front node from the queue.
        # # - Add its value to the current level.
        # # - Add its left child to the queue if it exists.
        # # - Add its right child to the queue if it exists.
        # # Once all nodes at the current level are processed, append the
        # # current level to the result.
        # # Repeat until the queue becomes empty.
        # # TC: O(n)
        # # - Every node is inserted into the queue exactly once: O(n).
        # # - Every node is removed from the queue exactly once: O(n).
        # # - Every node is processed exactly once: O(n).
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Queue can store up to O(n) nodes in the worst case.
        # # - Result array stores all n node values: O(n).
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes in the binary tree.

        # # handle the edge case where the tree is empty
        # if not root:
        #     return []

        # # initialize a deque with the root node
        # q = deque([root])

        # # initialize the result list to store all levels
        # res = []

        # # perform BFS until the queue becomes empty
        # while q:

        #     # initialize a list to store nodes at the current level
        #     level = []

        #     # store the number of nodes currently in the queue
        #     # these nodes belong to the same level
        #     n = len(q)

        #     # process all nodes belonging to the current level
        #     for i in range(n):

        #         # remove the leftmost node from the queue
        #         curr = q.popleft()

        #         # add the current node's left child to the queue if it exists
        #         if curr.left:
        #             q.append(curr.left)

        #         # add the current node's right child to the queue if it exists
        #         if curr.right:
        #             q.append(curr.right)

        #         # add the current node's value to the current level
        #         level.append(curr.val)

        #     # append the completed level to the result
        #     res.append(level)

        # # return the level order traversal
        # return res


        # 2nd Approach: Use DFS (Depth-First Search) with Recursion
        # to traverse the binary tree while keeping track of the current level.
        # Instead of processing nodes level by level using a queue,
        # recursively traverse the tree and maintain the level of each node.
        # For every node:
        # - Check whether the result list contains a list for the current level.
        # - If not, create a new list for that level.
        # - Append the current node's value to the corresponding level.
        # - Recursively traverse the left subtree at level + 1.
        # - Recursively traverse the right subtree at level + 1.
        # Since DFS explores the left subtree before the right subtree,
        # nodes are added to each level from left to right.
        # TC: O(n)
        # - Every node is visited exactly once: O(n).
        # - Appending each node's value to its corresponding level takes O(1)
        #   amortized time.
        # - Overall time complexity: O(n).
        # SC: O(h) auxiliary space for the recursion call stack.
        # - Recursive call stack can go up to O(h), where h is the tree height.
        # - Result list requires O(n) space.
        # - Overall space complexity including the result is O(n + h) = O(n).
        # where n = total number of nodes and h = height of the binary tree.

        # initialize the result list to store nodes at each level
        res = []

        # handle the edge case where the tree is empty
        if not root:
            return res

        # define a recursive DFS function that takes the current node
        # and its corresponding level as arguments
        def dfs(curr, level):

            # check if this is the first node encountered at this level
            if len(res) == level:

                # create a new list for the current level
                res.append([])

            # append the current node's value to its corresponding level
            res[level].append(curr.val)

            # recursively traverse the left subtree at the next level
            if curr.left:
                dfs(curr.left, level + 1)

            # recursively traverse the right subtree at the next level
            if curr.right:
                dfs(curr.right, level + 1)

        # start DFS traversal from the root at level 0
        dfs(root, 0)

        # return the level order traversal
        return res
