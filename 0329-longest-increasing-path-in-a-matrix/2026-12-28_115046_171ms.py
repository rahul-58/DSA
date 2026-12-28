# 329. Longest Increasing Path in a Matrix  [Hard]
# Topics: Array, Dynamic Programming, Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Memoization, Matrix, Directed Acyclic Graph
# Runtime: 171 ms (beats 18.77%) | Memory: 36.3 MB (beats 29.27%)
# Solved in 31 min
# Submitted: 2026-12-28 11:50
# https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:

        # 1st Approach: Use DFS + Memoization (Top-Down DP) to find the longest
        # increasing path starting from every cell.
        # From each cell, explore its 4 adjacent neighbors (up, down, left, right).
        # Move to a neighboring cell only if its value is strictly greater than
        # the previous cell's value.
        # Use prev to validate whether the current cell can be included
        # in the increasing path.
        # Maintain a DP dictionary where dp[(r, c)] represents the length
        # of the longest increasing path starting from cell (r, c).
        # Memoize using only (r, c), because the longest increasing path
        # starting from a cell is independent of the path used to reach it.
        # Explore all four directions and take the maximum path length.
        # Store the result in DP to avoid recomputing the same cell.
        # Finally, try every cell as a starting point and return the maximum.
        # TC: O(M * N)
        # - Iterate over every cell: O(M * N).
        # - Each cell is computed only once due to memoization.
        # - Each DFS call explores at most 4 neighbors: O(1).
        # - Overall time complexity: O(M * N).
        # SC: O(M * N)
        # - DP dictionary requires O(M * N) space.
        # - Recursion stack requires O(M * N) space in the worst case.
        # - Overall auxiliary space: O(M * N).
        # where M = number of rows and N = number of columns.

        rows, cols = len(matrix), len(matrix[0])

        # initialize the DP dictionary
        dp = {}

        # define DFS to find the longest increasing path
        def dfs(r, c, prev):

            # return 0 if out of bounds or current value is not increasing
            if (r < 0 or r == rows or c < 0 or c == cols or
                matrix[r][c] <= prev):
                return 0

            # return cached result if this cell was already computed
            if (r, c) in dp:
                return dp[(r, c)]

            # initialize the longest increasing path starting from this cell
            res = 1

            # explore all four adjacent directions
            res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))
            res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))

            # cache the longest increasing path starting from this cell
            dp[(r, c)] = res

            return res

        # initialize the answer
        ans = 0

        # try every cell as a starting point
        for i in range(rows):
            for j in range(cols):

                # update the maximum increasing path length
                ans = max(ans, dfs(i, j, float('-inf')))

        # return the longest increasing path found
        return ans
