# 200. Number of Islands  [Medium]
# Topics: Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix
# Runtime: 243 ms (beats 64.93%) | Memory: 22 MB (beats 32.57%)
# Solved in 3 min
# Submitted: 2026-12-27 15:49
# https://leetcode.com/problems/number-of-islands/

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # 1st Approach: Use DFS to count the number of disconnected components (islands).
        # Iterate over every cell in the grid and whenever we encounter an unvisited
        # cell with value '1', increment the island count and start DFS.
        # DFS explores all 4 neighboring directions (left, top, right, bottom) and
        # marks all connected land cells as visited so they are not counted again.
        # Water cells ('0') and already visited cells are skipped.
        # TC: O(n * m), SC: O(n * m) for the visited matrix and DFS recursion stack.

        # get the size of the matrix
        n = len(grid)
        m = len(grid[0])

        # keep track of visited elements
        vis = [[False for _ in range(m)] for _ in range(n)]

        # number of disconnected components (islands)
        cnt = 0

        # DFS to explore all connected land cells
        def dfs(i, j):

            # Base Case: if i and j are out of bounds, the cell is water,
            # or the cell has already been visited, skip it
            if i < 0 or i >= n or j < 0 or j >= m or grid[i][j] != '1' or vis[i][j]:
                return

            # mark the current cell as visited
            vis[i][j] = True

            # explore all 4 directions: left, top, right, bottom
            dfs(i, j - 1)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i + 1, j)

        # iterate over every cell in the grid
        for i in range(n):
            for j in range(m):

                # check if the current cell is unvisited land
                if not vis[i][j] and grid[i][j] == '1':

                    # increment island count and explore the connected component
                    cnt += 1
                    dfs(i, j)

        # return the total number of islands
        return cnt
