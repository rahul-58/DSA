# 542. 01 Matrix  [Medium]
# Topics: Array, Dynamic Programming, Breadth-First Search, Matrix
# Runtime: 168 ms (beats 18.11%) | Memory: 22.3 MB (beats 50.73%)
# Solved in 20 min
# Submitted: 2026-12-24 17:42
# https://leetcode.com/problems/01-matrix/

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        
        # Approach: Use Multi-Source BFS by adding all cells containing
        # 0 to the queue initially.
        # Starting BFS from all zero cells simultaneously ensures that
        # every cell is reached from its nearest zero cell first.
        # Maintain a distance matrix to store the shortest distance
        # of every cell from the nearest zero.
        # Once a cell is visited, mark its distance immediately so that
        # it is not added to the queue again.
        # TC: O(m * n), SC: O(m * n)

        m, n = len(mat), len(mat[0])

        q = deque()

        res = [[float('inf')] * n for _ in range(m)]

        # Add all zero cells to the queue as BFS starting points.
        for i in range(m):
            for j in range(n):

                if mat[i][j] == 0:

                    q.append((i, j))
                    res[i][j] = 0

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        # Perform Multi-Source BFS to calculate the nearest zero distance.
        while q:

            x, y = q.popleft()

            # Check all four neighboring cells.
            for dr, dc in directions:

                nr, nc = x + dr, y + dc

                # Make sure the neighboring cell is inside the matrix
                # and has not been visited yet.
                if 0 <= nr < m and 0 <= nc < n and res[nr][nc] == float('inf'):

                    # Update the distance from the nearest zero.
                    res[nr][nc] = res[x][y] + 1

                    # Add the neighboring cell to the queue.
                    q.append((nr, nc))

        return res
