# 695. Max Area of Island  [Medium]
# Topics: Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix
# Runtime: 16 ms (beats 87.03%) | Memory: 19.8 MB (beats 64.05%)
# Solved in 2 min
# Submitted: 2027-01-01 13:58
# https://leetcode.com/problems/max-area-of-island/

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        # # 1st Approach: Use DFS (Depth-First Search) to find the maximum area
        # # of an island in the grid.
        # # An island consists of 1's connected 4-directionally (up, down, left, right).
        # # Treat every cell containing 1 as part of an island and use DFS to explore
        # # all connected land cells belonging to that island.
        # # Whenever we encounter a cell with value 1, call DFS to calculate the
        # # total area of the current island.
        # # Mark each visited cell as 0 to avoid visiting it again and prevent
        # # counting the same cell multiple times.
        # # During DFS, count the current cell as 1 and recursively explore its
        # # four neighboring cells to calculate the total island area.
        # # Add the areas returned by all four recursive calls to get the
        # # total area of the current island.
        # # Iterate over the entire grid and update the maximum island area
        # # whenever a new island is discovered.
        # # If no island exists in the grid, return 0.
        # # TC: O(n * m)
        # # - Initialize grid dimensions and maximum area: O(1).
        # # - Iterate over every cell in the grid: O(n * m).
        # # - Each land cell is visited exactly once because visited cells are
        # #   marked as 0.
        # # - Each DFS call performs constant work and explores four directions: O(1).
        # # - Overall time complexity: O(n * m).
        # # SC: O(n * m)
        # # - Recursive DFS call stack can hold up to O(n * m) calls
        # #   in the worst case when the entire grid consists of land.
        # # - No additional data structure is used.
        # # - Overall auxiliary space is O(n * m).
        # # where n = number of rows and m = number of columns.

        # # get the number of rows and columns
        # n = len(grid)
        # m = len(grid[0])

        # # initialize the maximum island area
        # mx = 0

        # # function to calculate the area of an island using DFS
        # def dfs(row, col):

        #     # check for out of bounds or if the current cell is not land
        #     if row < 0 or row == n or col < 0 or col == m or grid[row][col] != 1:

        #         # return 0 because the cell does not contribute to the island area
        #         return 0

        #     # mark the current cell as visited
        #     grid[row][col] = 0

        #     # initialize the area with the current cell
        #     area = 1

        #     # explore the cell above the current cell
        #     area += dfs(row - 1, col)

        #     # explore the cell below the current cell
        #     area += dfs(row + 1, col)

        #     # explore the cell to the left of the current cell
        #     area += dfs(row, col - 1)

        #     # explore the cell to the right of the current cell
        #     area += dfs(row, col + 1)

        #     # return the total area of the current island
        #     return area

        # # iterate over every cell in the grid
        # for i in range(n):
        #     for j in range(m):

        #         # check if the current cell contains land
        #         if grid[i][j] == 1:

        #             # calculate the area of the current island using DFS
        #             area = dfs(i, j)

        #             # update the maximum island area
        #             mx = max(mx, area)

        # # return the maximum island area
        # return mx


        # 2nd Approach: Use BFS (Breadth-First Search) to find the maximum area
        # of an island in the grid.
        # An island consists of 1's connected 4-directionally (up, down, left, right).
        # Treat every cell containing 1 as part of an island and use BFS to explore
        # all connected land cells belonging to that island.
        # Whenever we encounter a cell with value 1, call BFS to calculate the
        # total area of the current island.
        # Use a queue to explore all neighboring land cells level by level.
        # Mark each visited cell as 0 when adding it to the queue to avoid
        # visiting the same cell multiple times.
        # Increment the island area whenever a new land cell is discovered.
        # Continue BFS until all connected land cells of the current island
        # have been visited.
        # Iterate over the entire grid and update the maximum island area
        # whenever a new island is discovered.
        # If no island exists in the grid, return 0.
        # TC: O(n * m)
        # - Initialize grid dimensions, directions, and maximum area: O(1).
        # - Iterate over every cell in the grid: O(n * m).
        # - Each land cell is added to the queue and processed exactly once
        #   because visited cells are marked as 0.
        # - Each BFS iteration explores four directions: O(1).
        # - Overall time complexity: O(n * m).
        # SC: O(n * m)
        # - BFS queue can hold up to O(n * m) cells in the worst case
        #   when the entire grid consists of land.
        # - Directions array requires O(1) space.
        # - Overall auxiliary space is O(n * m).
        # where n = number of rows and m = number of columns.

        # get the number of rows and columns
        n = len(grid)
        m = len(grid[0])

        # initialize the maximum island area
        mx = 0

        # traverse in four directions: down, up, right, and left
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        # function to calculate the area of an island using BFS
        def bfs(row, col):

            # create a deque to perform BFS
            q = deque()

            # mark the current cell as visited
            grid[row][col] = 0

            # add the current cell to the queue
            q.append((row, col))

            # initialize the area with the current cell
            res = 1

            # perform BFS until the queue becomes empty
            while q:

                # remove the leftmost cell from the queue
                r, c = q.popleft()

                # explore the four neighboring directions
                for dr, dc in directions:

                    # calculate the neighboring cell coordinates
                    nr, nc = dr + r, dc + c

                    # check for out of bounds or if the neighboring cell is not land
                    if nr < 0 or nr == n or nc < 0 or nc == m or grid[nr][nc] != 1:

                        # skip the invalid or already visited cell
                        continue

                    # mark the neighboring cell as visited
                    grid[nr][nc] = 0

                    # add the neighboring cell to the queue
                    q.append((nr, nc))

                    # increment the area because a new land cell is discovered
                    res += 1

            # return the total area of the current island
            return res

        # iterate over every cell in the grid
        for i in range(n):
            for j in range(m):

                # check if the current cell contains land
                if grid[i][j] == 1:

                    # calculate the area of the current island using BFS
                    area = bfs(i, j)

                    # update the maximum island area
                    mx = max(mx, area)

        # return the maximum island area
        return mx
