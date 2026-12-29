# 103. Binary Tree Zigzag Level Order Traversal  [Medium]
# Topics: Tree, Breadth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.4 MB (beats 15.27%)
# Solved in 10 min
# Submitted: 2026-12-28 22:00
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

        # 1st Approach: Use BFS (Breadth-First Search) with a Queue
        # to traverse the binary tree level by level.
        # Maintain a direction flag to alternate between left-to-right
        # and right-to-left traversal at every level.
        # Initialize the direction as left-to-right for the first level.
        # Process all nodes belonging to the current level before moving
        # to the next level.
        # At the beginning of every iteration, calculate the number of nodes
        # currently present in the queue.
        # These nodes belong to the same level.
        # Process exactly these nodes:
        # - Remove the front node from the queue.
        # - Add its value to the current level.
        # - Add its left child to the queue if it exists.
        # - Add its right child to the queue if it exists.
        # Always enqueue children in the normal left-to-right order.
        # Once all nodes at the current level are processed:
        # - If the current direction is right-to-left, reverse the level.
        # - Append the current level to the result.
        # - Toggle the direction for the next level.
        # Repeat until the queue becomes empty.
        # TC: O(n)
        # - Every node is inserted into the queue exactly once: O(n).
        # - Every node is removed from the queue exactly once: O(n).
        # - Every node is processed exactly once: O(n).
        # - Reversing levels takes O(n) time in total across all levels.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Queue can store up to O(n) nodes in the worst case.
        # - Result array stores all n node values: O(n).
        # - Current level requires up to O(n) additional space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes in the binary tree.

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize a deque with the root node
        q = deque([root])

        # initialize the result list to store all levels
        res = []

        # initialize the direction flag
        # True: left-to-right
        # False: right-to-left
        left_to_right = True

        # perform BFS until the queue becomes empty
        while q:

            # initialize a list to store nodes at the current level
            level = []

            # store the number of nodes currently in the queue
            # these nodes belong to the same level
            n = len(q)

            # process all nodes belonging to the current level
            for i in range(n):

                # remove the leftmost node from the queue
                curr = q.popleft()

                # add the current node's left child to the queue if it exists
                if curr.left:
                    q.append(curr.left)

                # add the current node's right child to the queue if it exists
                if curr.right:
                    q.append(curr.right)

                # add the current node's value to the current level
                level.append(curr.val)

            # reverse the current level if the direction is right-to-left
            if not left_to_right:
                level.reverse()

            # append the completed level to the result
            res.append(level)

            # toggle the direction for the next level
            left_to_right = not left_to_right

        # return the zigzag level order traversal
        return res
