# 103. Binary Tree Zigzag Level Order Traversal  [Medium]
# Topics: Tree, Breadth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.3 MB (beats 75.39%)
# Solved in 6 min
# Submitted: 2026-12-28 22:09
# https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:

        # # 1st Approach: Use BFS (Breadth-First Search) with a Queue
        # # to traverse the binary tree level by level.
        # # Maintain a direction flag to alternate between left-to-right
        # # and right-to-left traversal at every level.
        # # Initialize the direction as left-to-right for the first level.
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
        # # Always enqueue children in the normal left-to-right order.
        # # Once all nodes at the current level are processed:
        # # - If the current direction is right-to-left, reverse the level.
        # # - Append the current level to the result.
        # # - Toggle the direction for the next level.
        # # Repeat until the queue becomes empty.
        # # TC: O(n)
        # # - Every node is inserted into the queue exactly once: O(n).
        # # - Every node is removed from the queue exactly once: O(n).
        # # - Every node is processed exactly once: O(n).
        # # - Reversing levels takes O(n) time in total across all levels.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Queue can store up to O(n) nodes in the worst case.
        # # - Result array stores all n node values: O(n).
        # # - Current level requires up to O(n) additional space.
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes in the binary tree.

        # # handle the edge case where the tree is empty
        # if not root:
        #     return []

        # # initialize a deque with the root node
        # q = deque([root])

        # # initialize the result list to store all levels
        # res = []

        # # initialize the direction flag
        # # True: left-to-right
        # # False: right-to-left
        # left_to_right = True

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

        #     # reverse the current level if the direction is right-to-left
        #     if not left_to_right:
        #         level.reverse()

        #     # append the completed level to the result
        #     res.append(level)

        #     # toggle the direction for the next level
        #     left_to_right = not left_to_right

        # # return the zigzag level order traversal
        # return res


        # 2nd Approach: Use DFS (Depth-First Search) with Recursion
        # to traverse the binary tree and store node values level by level.
        # Pass the current depth as an argument during recursion.
        # Use the current depth to determine the direction of each level:
        # - Even level: left-to-right.
        # - Odd level: right-to-left.
        # For every recursive call:
        # - If the current level does not exist in the result, create a new level.
        # - Append the current node's value to the current level.
        # Recursively visit the left subtree.
        # Recursively visit the right subtree.
        # Since DFS visits nodes from left to right, values are initially
        # stored in left-to-right order at every level.
        # After DFS completes, reverse every odd-indexed level
        # to achieve the zigzag traversal order.
        # TC: O(n)
        # - Every node is visited exactly once: O(n).
        # - Reversing all odd-indexed levels takes O(n) total.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Recursion stack can take O(h) space, where h is tree height.
        # - Result array stores all n node values: O(n).
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the tree.

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the result list to store all levels
        res = []

        # define a recursive DFS function
        def dfs(curr, level):

            # if the current level does not exist in the result,
            # initialize a new list for that level
            if level == len(res):
                res.append([])

            # add the current node's value to the current level
            res[level].append(curr.val)

            # recursively traverse the left subtree
            if curr.left:
                dfs(curr.left, level + 1)

            # recursively traverse the right subtree
            if curr.right:
                dfs(curr.right, level + 1)

        # start DFS from the root at level 0
        dfs(root, 0)

        # reverse every odd-indexed level to achieve zigzag order
        for i in range(len(res)):
            if i % 2 != 0:
                res[i].reverse()

        # return the zigzag level order traversal
        return res
