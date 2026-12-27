# 200. Number of Islands  [Medium]
# Topics: Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix
# Runtime: 252 ms (beats 44.55%) | Memory: 21.5 MB (beats 50.02%)
# Solved in 4 min
# Submitted: 2026-12-27 15:54
# https://leetcode.com/problems/number-of-islands/

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # # 1st Approach: Use DFS to count the number of disconnected components (islands).
        # # Iterate over every cell in the grid and whenever we encounter an unvisited
        # # cell with value '1', increment the island count and start DFS.
        # # DFS explores all 4 neighboring directions (left, top, right, bottom) and
        # # marks all connected land cells as visited so they are not counted again.
        # # Water cells ('0') and already visited cells are skipped.
        # # TC: O(n * m), SC: O(n * m) for the visited matrix and DFS recursion stack.

        # # get the size of the matrix
        # n = len(grid)
        # m = len(grid[0])

        # # keep track of visited elements
        # vis = [[False for _ in range(m)] for _ in range(n)]

        # # number of disconnected components (islands)
        # cnt = 0

        # # DFS to explore all connected land cells
        # def dfs(i, j):

        #     # Base Case: if i and j are out of bounds, the cell is water,
        #     # or the cell has already been visited, skip it
        #     if i < 0 or i >= n or j < 0 or j >= m or grid[i][j] != '1' or vis[i][j]:
        #         return

        #     # mark the current cell as visited
        #     vis[i][j] = True

        #     # explore all 4 directions: left, top, right, bottom
        #     dfs(i, j - 1)
        #     dfs(i - 1, j)
        #     dfs(i, j + 1)
        #     dfs(i + 1, j)

        # # iterate over every cell in the grid
        # for i in range(n):
        #     for j in range(m):

        #         # check if the current cell is unvisited land
        #         if not vis[i][j] and grid[i][j] == '1':

        #             # increment island count and explore the connected component
        #             cnt += 1
        #             dfs(i, j)

        # # return the total number of islands
        # return cnt


        # 2nd Approach: Use BFS to count the number of disconnected components (islands).
        # Iterate over every cell in the grid and whenever we encounter an unvisited
        # cell with value '1', increment the island count and start BFS.
        # BFS explores all 4 neighboring directions (left, top, right, bottom) and
        # marks all connected land cells as visited by adding them to the queue.
        # This ensures that each land cell is visited only once and is not counted again.
        # Water cells ('0') and already visited cells are skipped.
        # TC: O(n * m), SC: O(n * m) for the visited matrix and BFS queue.

        # get the size of the matrix
        n = len(grid)
        m = len(grid[0])

        # keep track of visited elements
        vis = [[False for _ in range(m)] for _ in range(n)]

        # number of disconnected components (islands)
        cnt = 0

        # BFS to explore all connected land cells
        def bfs(i, j):

            # initialize the queue with the starting land cell
            q = deque([(i, j)])

            # mark the starting cell as visited
            vis[i][j] = True

            # process all connected land cells
            while q:

                # get the current cell from the queue
                r, c = q.popleft()

                # move in all 4 directions: left, top, right, bottom
                directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]

                for dr, dc in directions:

                    nr, nc = r + dr, c + dc

                    # check if the neighboring cell is within bounds,
                    # contains land, and has not been visited
                    if (0 <= nr < n and 0 <= nc < m 
                        and grid[nr][nc] == '1' and not vis[nr][nc]):

                        # mark the neighboring cell as visited
                        vis[nr][nc] = True

                        # add the neighboring cell to the queue
                        q.append((nr, nc))

        # iterate over every cell in the grid
        for i in range(n):
            for j in range(m):

                # check if the current cell is unvisited land
                if not vis[i][j] and grid[i][j] == '1':

                    # increment island count and explore the connected component
                    cnt += 1
                    bfs(i, j)

        # return the total number of islands
        return cnt
