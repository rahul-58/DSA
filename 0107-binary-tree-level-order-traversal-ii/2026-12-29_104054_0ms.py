# 107. Binary Tree Level Order Traversal II  [Medium]
# Topics: Tree, Breadth-First Search, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.6 MB (beats 8.3%)
# Solved in 4 min
# Submitted: 2026-12-29 10:40
# https://leetcode.com/problems/binary-tree-level-order-traversal-ii/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:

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
        # # Finally, reverse the result to return the levels from bottom to top.
        # # TC: O(n)
        # # - Every node is inserted into the queue exactly once: O(n).
        # # - Every node is removed from the queue exactly once: O(n).
        # # - Every node is processed exactly once: O(n).
        # # - Reversing the result takes O(h), where h is the tree height.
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

        #         # add the current node's value to the current level
        #         level.append(curr.val)

        #         # add the current node's left child to the queue if it exists
        #         if curr.left:
        #             q.append(curr.left)

        #         # add the current node's right child to the queue if it exists
        #         if curr.right:
        #             q.append(curr.right)

        #     # append the completed level to the result
        #     res.append(level)

        # # reverse the result to return the levels from bottom to top
        # return res[::-1]


        # 2nd Approach: Use DFS (Depth-First Search) recursively and pass
        # the current level as an argument.
        # For each node, check whether a list exists for its corresponding level.
        # If not, create a new list.
        # Add the current node's value to its corresponding level.
        # Recursively traverse the left and right subtrees while increasing
        # the level by 1.
        # Since DFS traverses the left subtree before the right subtree,
        # nodes are added to their corresponding levels from left to right.
        # Finally, reverse the result to return levels from bottom to top.
        # TC: O(n)
        # - Every node is visited and processed exactly once: O(n).
        # - Appending each node's value takes O(1) amortized time.
        # - Reversing the result takes O(h), where h is the tree height.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores all n node values: O(n).
        # - Recursive call stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the binary tree.

        # handle the edge case where the tree is empty
        if not root:
            return []

        # initialize the result list to store all levels
        res = []

        # define a recursive DFS function that takes the current node and level
        def dfs(node, level):

            # create a new list if this level hasn't been visited yet
            if len(res) == level:
                res.append([])

            # add the current node's value to its corresponding level
            res[level].append(node.val)

            # recursively explore the left subtree at the next level
            if node.left:
                dfs(node.left, level + 1)

            # recursively explore the right subtree at the next level
            if node.right:
                dfs(node.right, level + 1)

        # start DFS from the root at level 0
        dfs(root, 0)

        # reverse the result to return the levels from bottom to top
        return res[::-1]
