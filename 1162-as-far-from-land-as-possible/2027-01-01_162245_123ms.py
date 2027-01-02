# 1162. As Far from Land as Possible  [Medium]
# Topics: Array, Dynamic Programming, Breadth-First Search, Matrix
# Runtime: 123 ms (beats 55.66%) | Memory: 20.4 MB (beats 31.89%)
# Solved in 37 min
# Submitted: 2027-01-01 16:22
# https://leetcode.com/problems/as-far-from-land-as-possible/

from collections import deque

class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:

        # 1st Approach: Use Multi-Source BFS to find the maximum distance
        # from any water cell to its nearest land cell.
        # Initially, add all land cells to the queue because they act as
        # multiple starting points for BFS.
        # Treat every land cell as a source with distance 0.
        # Process the queue using BFS, exploring all four neighboring cells.
        # Whenever we encounter an unvisited water cell, mark it as visited
        # and add it to the queue with an incremented distance.
        # Since BFS explores cells level by level, the first time we reach
        # a water cell, we have found its shortest distance from land.
        # Keep track of the distance at every BFS level.
        # The last BFS level represents the water cells farthest from land.
        # Return the maximum distance.
        # If the grid contains only land or only water, return -1.
        # TC: O(rows * cols)
        # - Initialize the queue with all land cells: O(rows * cols).
        # - BFS visits every cell at most once: O(rows * cols).
        # - Every cell has at most four neighbors.
        # - Overall time complexity: O(rows * cols).
        # SC: O(rows * cols)
        # - BFS queue can hold up to O(rows * cols) cells.
        # - Visited information is stored by modifying the grid.
        # where rows = number of rows and cols = number of columns.

        # get the number of rows and columns
        rows, cols = len(grid), len(grid[0])

        # initialize the maximum distance
        res = -1

        # create a deque to perform BFS
        q = deque()

        # iterate over the grid
        for r in range(rows):
            for c in range(cols):

                # add all land cells to the queue
                if grid[r][c] == 1:

                    # tuple (dist, row, col)
                    q.append((0, r, c))

        # check if the grid contains only land or only water
        if not q or len(q) == rows * cols:
            return -1

        # traverse in four directions
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        # perform BFS until the queue becomes empty
        while q:

            # remove the leftmost element from the queue
            d, r, c = q.popleft()

            # update the maximum distance
            res = max(res, d)

            # iterate over the four directions
            for dr, dc in directions:

                # calculate the neighboring coordinates
                nr, nc = r + dr, c + dc

                # check if the neighboring cell is inside the grid
                if 0 <= nr < rows and 0 <= nc < cols:

                    # check if the neighboring cell is unvisited water
                    if grid[nr][nc] == 0:

                        # mark the water cell as visited
                        grid[nr][nc] = 1

                        # add the neighboring cell to the queue
                        q.append((d + 1, nr, nc))

        # return the maximum distance from land
        return res
