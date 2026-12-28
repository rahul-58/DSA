# 417. Pacific Atlantic Water Flow  [Medium]
# Topics: Array, Depth-First Search, Breadth-First Search, Matrix
# Runtime: 27 ms (beats 71.72%) | Memory: 22 MB (beats 50.42%)
# Solved in 7 min
# Submitted: 2026-12-27 17:46
# https://leetcode.com/problems/pacific-atlantic-water-flow/

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        
        # 1st Approach: Use DFS to find all cells that can reach both the Pacific and Atlantic oceans.
        # Instead of starting DFS from every cell and checking which ocean it can reach,
        # perform reverse DFS starting from the ocean boundaries.
        # For the Pacific Ocean, start DFS from the left column and top row.
        # For the Atlantic Ocean, start DFS from the right column and bottom row.
        # During reverse DFS, move to neighboring cells whose heights are greater than
        # or equal to the current cell because water can flow from higher to lower heights.
        # Maintain separate visited matrices for the Pacific and Atlantic oceans.
        # Finally, return all cells that are visited in both matrices.
        # TC: O(r * c)
        # - Each cell is visited at most once during Pacific DFS: O(r * c).
        # - Each cell is visited at most once during Atlantic DFS: O(r * c).
        # - Each cell checks at most 4 neighboring directions: O(1).
        # - Iterate through the grid to find cells reachable by both oceans: O(r * c).
        # SC: O(r * c)
        # - Pacific and Atlantic visited matrices each require O(r * c) space.
        # - DFS recursion stack can take O(r * c) space in the worst case.
        # - Overall auxiliary space is O(r * c).

        # Edge case: if there are no rows or columns
        if not heights or not heights[0]:
            return []

        # get the size of the matrix
        r = len(heights)
        c = len(heights[0])

        # initialize two visited matrices for Pacific and Atlantic
        pacific_visited = [[False] * c for _ in range(r)]
        atlantic_visited = [[False] * c for _ in range(r)]

        # in a matrix, we can move in all 4 directions: top, bottom, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # DFS to find all cells that can reach the given ocean
        def dfs(i, j, vis):

            # Base Case: if i or j is out of bounds or the cell is already visited,
            # skip the current cell
            if i < 0 or i >= r or j < 0 or j >= c or vis[i][j]:
                return

            # mark the current cell as visited
            vis[i][j] = True

            # explore all 4 neighboring directions
            for di, dj in directions:

                new_i, new_j = i + di, j + dj

                # check if the neighboring cell is within bounds
                if 0 <= new_i < r and 0 <= new_j < c:

                    # reverse flow: move to neighboring cells with equal or greater height
                    if heights[new_i][new_j] >= heights[i][j]:

                        # continue DFS from the neighboring cell
                        dfs(new_i, new_j, vis)

        # perform DFS from the Pacific Ocean borders (left column and top row)
        for i in range(r):

            # left border belongs to the Pacific Ocean
            dfs(i, 0, pacific_visited)

            # right border belongs to the Atlantic Ocean
            dfs(i, c - 1, atlantic_visited)

        # perform DFS from the Pacific Ocean and Atlantic Ocean borders (top and bottom rows)
        for j in range(c):

            # top border belongs to the Pacific Ocean
            dfs(0, j, pacific_visited)

            # bottom border belongs to the Atlantic Ocean
            dfs(r - 1, j, atlantic_visited)

        # find all cells that can reach both the Pacific and Atlantic oceans
        result = []

        for i in range(r):
            for j in range(c):

                # check if the current cell is reachable from both oceans
                if pacific_visited[i][j] and atlantic_visited[i][j]:

                    # add the coordinates to the result
                    result.append([i, j])

        # return all cells that can reach both oceans
        return result
