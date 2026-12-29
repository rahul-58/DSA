# 1161. Maximum Level Sum of a Binary Tree  [Medium]
# Topics: Tree, Depth-First Search, Breadth-First Search, Binary Tree
# Runtime: 38 ms (beats 13.57%) | Memory: 23.1 MB (beats 28.37%)
# Solved in 4 min
# Submitted: 2026-12-29 12:00
# https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:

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
        # # - Add its value to the current level sum.
        # # - Add its left child to the queue if it exists.
        # # - Add its right child to the queue if it exists.
        # # Once all nodes at the current level are processed:
        # # - Compare the current level sum with the maximum level sum.
        # # - If the current level sum is greater, update the maximum sum.
        # # - Update the result with the current level number.
        # # Increment the level number before processing the next level.
        # # Repeat until the queue becomes empty.
        # # TC: O(n)
        # # - Every node is inserted into the queue exactly once: O(n).
        # # - Every node is removed from the queue exactly once: O(n).
        # # - Every node is processed exactly once: O(n).
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Queue can store up to O(n) nodes in the worst case.
        # # - Only a constant amount of additional variables are used: O(1).
        # # - Overall space complexity: O(n).
        # # where n = total number of nodes in the binary tree.

        # # handle the edge case where the tree is empty
        # if not root:
        #     return 0

        # # initialize the result with level 1
        # res = 1

        # # initialize a deque with the root node
        # q = deque([root])

        # # initialize the current level with 1
        # level = 1

        # # initialize the maximum level sum to negative infinity
        # maxi = float('-inf')

        # # perform BFS until the queue becomes empty
        # while q:

        #     # initialize the sum of the current level
        #     level_sum = 0

        #     # store the number of nodes currently in the queue
        #     # these nodes belong to the same level
        #     size = len(q)

        #     # process all nodes belonging to the current level
        #     for i in range(size):

        #         # remove the leftmost node from the queue
        #         node = q.popleft()

        #         # add the current node's value to the level sum
        #         level_sum += node.val

        #         # add the current node's left child to the queue if it exists
        #         if node.left:
        #             q.append(node.left)

        #         # add the current node's right child to the queue if it exists
        #         if node.right:
        #             q.append(node.right)

        #     # update the maximum level sum and result if the current sum is greater
        #     if level_sum > maxi:
        #         maxi = level_sum
        #         res = level

        #     # increment the level number for the next iteration
        #     level += 1

        # # return the level with the maximum sum
        # return res


        # 2nd Approach: Use DFS (Depth-First Search) recursively and pass
        # the current level as an argument.
        # Maintain a result array where each index stores the sum of nodes
        # belonging to the corresponding level.
        # For each node:
        # - Check whether a sum exists for its current level.
        # - If not, initialize a new level sum with 0.
        # - Add the current node's value to its corresponding level sum.
        # - Recursively traverse the left and right subtrees while increasing
        #   the level by 1.
        # Once DFS is complete, iterate over the result array:
        # - Compare each level sum with the maximum level sum.
        # - If the current sum is greater, update the maximum sum.
        # - Store the corresponding level.
        # Finally, return the level with the maximum sum.
        # Add 1 to the index because levels are zero-indexed in the result array.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Iterating over the result array takes O(h).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores one sum per level: O(h).
        # - Recursive call stack takes O(h) space.
        # - Overall auxiliary space complexity: O(h).
        # where n = total number of nodes and h = height of the binary tree.

        # initialize the result list to store the sum of each level
        res = []

        # define a recursive DFS function that takes the current node and level
        def dfs(node, level):

            # return if the current node is None
            if not node:
                return

            # create a new level sum if this level hasn't been visited yet
            if level == len(res):
                res.append(0)

            # add the current node's value to its corresponding level sum
            res[level] += node.val

            # recursively explore the left subtree at the next level
            dfs(node.left, level + 1)

            # recursively explore the right subtree at the next level
            dfs(node.right, level + 1)

        # start DFS from the root node at level 0
        dfs(root, 0)

        # initialize the maximum level sum to negative infinity
        maxi = float('-inf')

        # initialize the level with the maximum sum
        ans_level = 0

        # iterate over the sum of each level
        for i, s in enumerate(res):

            # update the maximum sum and level if the current sum is greater
            if s > maxi:
                maxi = s
                ans_level = i

        # return the level number using 1-based indexing
        return ans_level + 1
