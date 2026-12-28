# 329. Longest Increasing Path in a Matrix  [Hard]
# Topics: Array, Dynamic Programming, Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Memoization, Matrix, Directed Acyclic Graph
# Runtime: 141 ms (beats 47.05%) | Memory: 20.2 MB (beats 91.61%)
# Solved in 9 min
# Submitted: 2026-12-28 12:00
# https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:

        # # 1st Approach: Use DFS + Memoization (Top-Down DP) to find the longest
        # # increasing path starting from every cell.
        # # From each cell, explore its 4 adjacent neighbors (up, down, left, right).
        # # Move to a neighboring cell only if its value is strictly greater than
        # # the previous cell's value.
        # # Use prev to validate whether the current cell can be included
        # # in the increasing path.
        # # Maintain a DP dictionary where dp[(r, c)] represents the length
        # # of the longest increasing path starting from cell (r, c).
        # # Memoize using only (r, c), because the longest increasing path
        # # starting from a cell is independent of the path used to reach it.
        # # Explore all four directions and take the maximum path length.
        # # Store the result in DP to avoid recomputing the same cell.
        # # Finally, try every cell as a starting point and return the maximum.
        # # TC: O(M * N)
        # # - Iterate over every cell: O(M * N).
        # # - Each cell is computed only once due to memoization.
        # # - Each DFS call explores at most 4 neighbors: O(1).
        # # - Overall time complexity: O(M * N).
        # # SC: O(M * N)
        # # - DP dictionary requires O(M * N) space.
        # # - Recursion stack requires O(M * N) space in the worst case.
        # # - Overall auxiliary space: O(M * N).
        # # where M = number of rows and N = number of columns.

        # rows, cols = len(matrix), len(matrix[0])

        # # initialize the DP dictionary
        # dp = {}

        # # define DFS to find the longest increasing path
        # def dfs(r, c, prev):

        #     # return 0 if out of bounds or current value is not increasing
        #     if (r < 0 or r == rows or c < 0 or c == cols or
        #         matrix[r][c] <= prev):
        #         return 0

        #     # return cached result if this cell was already computed
        #     if (r, c) in dp:
        #         return dp[(r, c)]

        #     # initialize the longest increasing path starting from this cell
        #     res = 1

        #     # explore all four adjacent directions
        #     res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))
        #     res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))
        #     res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))
        #     res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))

        #     # cache the longest increasing path starting from this cell
        #     dp[(r, c)] = res

        #     return res

        # # initialize the answer
        # ans = 0

        # # try every cell as a starting point
        # for i in range(rows):
        #     for j in range(cols):

        #         # update the maximum increasing path length
        #         ans = max(ans, dfs(i, j, float('-inf')))

        # # return the longest increasing path found
        # return ans


        # 2nd Approach: Use BFS + Topological Sorting (Kahn's Algorithm)
        # with edges directed from smaller values to greater values.
        # Treat every cell as a node in a directed graph.
        # Add a directed edge from a cell to its adjacent neighbor if
        # the neighbor has a strictly greater value.
        # Calculate the indegree of every cell, which represents the number
        # of adjacent cells having smaller values.
        # Initially, add all cells with indegree 0 to the queue because
        # they are local minimums and have no smaller neighboring cells.
        # Process the queue level by level using BFS.
        # For every processed cell, explore its 4 adjacent neighbors.
        # Consider only neighbors having a greater value than the current cell.
        # Decrease the indegree of each greater neighbor because its smaller
        # neighboring cell has been processed.
        # Whenever a neighbor's indegree becomes 0, add it to the queue.
        # Each BFS level represents one step in an increasing path.
        # The number of BFS levels gives the longest increasing path.
        # TC: O(M * N)
        # - Calculate indegree of every cell: O(M * N).
        # - Initialize queue with cells having indegree 0: O(M * N).
        # - BFS processes every cell exactly once: O(M * N).
        # - Each cell explores at most 4 adjacent neighbors: O(1).
        # - Overall time complexity: O(M * N).
        # SC: O(M * N)
        # - Indegree matrix requires O(M * N) space.
        # - BFS queue requires O(M * N) space in the worst case.
        # - Overall auxiliary space: O(M * N).
        # where M = number of rows and N = number of columns.

        # get the number of rows and columns
        rows, cols = len(matrix), len(matrix[0])

        # define the four possible directions
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # initialize the indegree matrix
        indegree = [[0] * cols for _ in range(rows)]

        # create a queue to perform BFS
        q = deque()

        # calculate the indegree of every cell
        for i in range(rows):
            for j in range(cols):

                # explore all four adjacent directions
                for dr, dc in directions:

                    # calculate the neighboring cell position
                    nr = i + dr
                    nc = j + dc

                    # check if the neighboring cell is within bounds
                    if 0 <= nr < rows and 0 <= nc < cols:

                        # increment indegree if the neighbor is smaller
                        if matrix[nr][nc] < matrix[i][j]:
                            indegree[i][j] += 1

                # add cells having indegree 0 to the queue
                # these cells are local minimums
                if indegree[i][j] == 0:
                    q.append((i, j))

        # initialize the longest increasing path length
        ans = 0

        # perform BFS until the queue becomes empty
        while q:

            # process all cells belonging to the current BFS level
            for _ in range(len(q)):

                # remove the leftmost cell from the queue
                r, c = q.popleft()

                # explore all four adjacent directions
                for dr, dc in directions:

                    # calculate the neighboring cell position
                    nr = r + dr
                    nc = c + dc

                    # check if the neighboring cell is within bounds
                    if 0 <= nr < rows and 0 <= nc < cols:

                        # process only neighbors having greater values
                        if matrix[nr][nc] > matrix[r][c]:

                            # decrease indegree because the smaller
                            # neighboring cell has been processed
                            indegree[nr][nc] -= 1

                            # if indegree becomes 0, all smaller neighbors
                            # have been processed, so add the cell to the queue
                            if indegree[nr][nc] == 0:
                                q.append((nr, nc))

            # increment the BFS level
            ans += 1

        # return the longest increasing path
        return ans
