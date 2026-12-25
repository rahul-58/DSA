# 987. Vertical Order Traversal of a Binary Tree  [Hard]
# Topics: Hash Table, Tree, Depth-First Search, Breadth-First Search, Sorting, Binary Tree
# Runtime: 0 ms (beats 100%) | Memory: 19.5 MB (beats 22.35%)
# Submitted: 2026-12-25 11:40
# https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        
        # # Approach: Use BFS to traverse the tree and maintain the row and
        # # column coordinates of each node.
        # # Group nodes based on their column index.
        # # Store (row, value) for each node in the corresponding column.
        # # Sort the columns from left to right.
        # # Within each column, sort nodes based on:
        # # 1. Row in ascending order.
        # # 2. Node value in ascending order when rows are equal.
        # # TC: O(n log n)
        # # BFS traversal: O(n)
        # # Sorting column indices: O(k log k), where k is the number of columns.
        # # Sorting nodes within columns: O(n log n) overall.
        # # Extracting node values: O(n).
        # # SC: O(n), for the queue, column hashmap, and result array.

        # if not root:
        #     return []

        # cols = defaultdict(list)

        # res = []

        # # Store node, (row, col) tuple in queue
        # q = deque([(root, (0, 0))])

        # while q:

        #     node, (r, c) = q.popleft()

        #     # Store row and node value in the corresponding column
        #     cols[c].append((r, node.val))

        #     if node.left:
        #         q.append((node.left, (r + 1, c - 1)))

        #     if node.right:
        #         q.append((node.right, (r + 1, c + 1)))

        # # Iterate over columns from left to right
        # for c in sorted(cols):

        #     # Sort nodes by row and then by value
        #     cols[c].sort()

        #     # Extract node values from the current column
        #     res.append([val for r, val in cols[c]])

        # return res


        # 2nd Approach: Use DFS to traverse the tree and maintain the row and
        # column coordinates of each node.
        # Group nodes based on their column index.
        # Store (row, value) for each node in the corresponding column.
        # Sort the columns from left to right.
        # Within each column, sort nodes based on:
        # 1. Row in ascending order.
        # 2. Node value in ascending order when rows are equal.
        # TC: O(n log n)
        # DFS traversal: O(n)
        # Sorting column indices: O(k log k), where k is the number of columns.
        # Sorting nodes within columns: O(n log n) overall.
        # Extracting node values: O(n).
        # SC: O(n), for the recursion stack, column hashmap, and result array.

        if not root:
            return []

        cols = defaultdict(list)

        res = []

        # DFS traversal to maintain row and column coordinates
        def dfs(node, r, c):

            if not node:
                return

            # Store row and node value in the corresponding column
            cols[c].append((r, node.val))

            # Traverse left subtree
            dfs(node.left, r + 1, c - 1)

            # Traverse right subtree
            dfs(node.right, r + 1, c + 1)

        # Start DFS from root at row 0 and column 0
        dfs(root, 0, 0)

        # Iterate over columns from left to right
        for c in sorted(cols):

            # Sort nodes by row and then by value
            cols[c].sort()

            # Extract node values from the current column
            res.append([val for r, val in cols[c]])

        return res
