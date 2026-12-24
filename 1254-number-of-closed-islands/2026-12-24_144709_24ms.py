# 1254. Number of Closed Islands  [Medium]
# Topics: Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix
# Runtime: 24 ms (beats 12.16%) | Memory: 21 MB (beats 7.76%)
# Solved in 20 min after 1 failed attempt
# Submitted: 2026-12-24 14:47
# https://leetcode.com/problems/number-of-closed-islands/

class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        
        # # 1st Approach: Use BFS to find all connected components of land cells (0s).
        # # For each component, check whether it is a closed island by determining
        # # if any cell in the component touches the boundary of the grid.
        # # If any cell touches the boundary, the island is not closed.
        # # Otherwise, increment the count of closed islands.
        # # Use a visited matrix to avoid processing the same land cell multiple times.
        # # TC: O(m * n), SC: O(m * n)

        # from collections import deque

        # m, n = len(grid), len(grid[0])

        # # mark every cell as not visited
        # visited = [[False] * n for _ in range(m)]

        # def bfs(x, y):

        #     # add the curr cell to the queue
        #     q = deque([(x, y)])

        #     # mark it as visited
        #     visited[x][y] = True

        #     # assume the island is closed
        #     closed = True

        #     # define the 4 directions
        #     directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        #     # iterate until the queue is empty
        #     while q:

        #         # pop the leftmost cell
        #         x, y = q.popleft()

        #         # iterate over the directions
        #         for i in range(4):

        #             # get the new directions
        #             r, c = x + directions[i][0], y + directions[i][1]

        #             # check if the neighboring cell is outside the grid
        #             if r < 0 or r >= m or c < 0 or c >= n:

        #                 # mark the island as not closed
        #                 closed = False

        #             # if the neighboring cell is land and not visited
        #             elif grid[r][c] == 0 and not visited[r][c]:

        #                 # add it to the queue
        #                 q.append((r, c))

        #                 # mark it as visited
        #                 visited[r][c] = True

        #     # return whether the island is closed
        #     return closed

        # res = 0

        # # iterate over all the cells
        # for i in range(m):

        #     for j in range(n):

        #         # if the curr cell is unvisited land, explore its island using BFS
        #         if grid[i][j] == 0 and not visited[i][j]:

        #             # increment res if the island is closed
        #             if bfs(i, j):
        #                 res += 1

        # # return the total number of closed islands
        # return res


        # # 2nd Approach: Use DFS to find all connected components of land cells (0s).
        # # For each component, check whether it is a closed island by determining
        # # if any neighboring position goes outside the grid boundaries.
        # # If any cell touches the boundary, the island is not closed.
        # # Otherwise, increment the count of closed islands.
        # # Use a visited matrix to avoid processing the same land cell multiple times.
        # # TC: O(m * n), SC: O(m * n)

        # m, n = len(grid), len(grid[0])

        # # mark every cell as not visited
        # visited = [[False] * n for _ in range(m)]

        # def dfs(x, y):

        #     # mark the curr cell as visited
        #     visited[x][y] = True

        #     # assume the island is closed
        #     closed = True

        #     # define the 4 directions
        #     directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        #     # iterate over the directions
        #     for i in range(4):

        #         # get the location of neighboring cells
        #         r, c = x + directions[i][0], y + directions[i][1]

        #         # check if the neighboring position is outside the grid
        #         if r < 0 or r >= m or c < 0 or c >= n:

        #             # mark the island as not closed
        #             closed = False

        #         # if the neighboring cell is land and not visited
        #         elif grid[r][c] == 0 and not visited[r][c]:

        #             # recursively explore the neighboring cell
        #             if not dfs(r, c):

        #                 # mark the island as not closed
        #                 closed = False

        #     # return whether the island is closed
        #     return closed

        # res = 0

        # # iterate over all the cells
        # for i in range(m):

        #     for j in range(n):

        #         # if the curr cell is unvisited land, explore its island using DFS
        #         if grid[i][j] == 0 and not visited[i][j]:

        #             # increment res if the island is closed
        #             if dfs(i, j):
        #                 res += 1

        # # return the total number of closed islands
        # return res


        # 3rd Approach: Use DSU (Disjoint Set Union) to group all connected
        # land cells (0) into separate connected components.
        # Each land cell is initially treated as an independent component.
        # During a single grid traversal:
        # 1. Initialize whether the current land cell touches the boundary.
        # 2. Union the current land cell with its UP and LEFT land neighbors.
        # We only check UP and LEFT because these neighbors have already
        # been processed during the current top-to-bottom, left-to-right traversal.
        # This ensures their boundary information is already initialized.
        # Maintain a boundary array to track whether a component contains
        # at least one land cell touching the grid boundary.
        # Whenever two components are merged, propagate their boundary
        # information to the merged component.
        # Finally, count only the representative (root) of each component
        # whose boundary flag is False.
        # TC: O(m * n * alpha(m * n)), SC: O(m * n)

        m, n = len(grid), len(grid[0])

        parent = list(range(m * n))
        rank = [0] * (m * n)
        boundary = [False] * (m * n)

        # Find the representative (root) using path compression
        def find(x):

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        # Merge two components using union by rank
        def union(x, y):

            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px

            # The merged component touches the boundary if either
            # of the original components touched the boundary.
            boundary[px] = boundary[px] or boundary[py]

            if rank[px] == rank[py]:
                rank[px] += 1

        # Only check UP and LEFT because these cells have already been processed.
        directions = [(-1, 0), (0, -1)]

        # Step 1: Initialize boundary information and union adjacent land cells.
        for r in range(m):
            for c in range(n):

                if grid[r][c] == 0:

                    idx = r * n + c

                    # Mark whether the current land cell touches the grid boundary.
                    boundary[idx] = (
                        r == 0 or c == 0 or r == m - 1 or c == n - 1
                    )

                    # Check the UP and LEFT neighbors.
                    for dr, dc in directions:

                        nr = r + dr
                        nc = c + dc

                        # Make sure the neighboring cell is inside the grid.
                        if 0 <= nr < m and 0 <= nc < n:

                            # Union the current cell with its neighboring land cell.
                            if grid[nr][nc] == 0:

                                nidx = nr * n + nc
                                union(idx, nidx)

        # Step 2: Count closed islands.
        closed_islands = 0

        for r in range(m):
            for c in range(n):

                if grid[r][c] == 0:

                    idx = r * n + c
                    root = find(idx)

                    # Count only the root to avoid counting the same
                    # connected component multiple times.
                    # A component is closed if none of its land cells
                    # touches the grid boundary.
                    if root == idx and not boundary[root]:
                        closed_islands += 1

        return closed_islands
