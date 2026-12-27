# 778. Swim in Rising Water  [Hard]
# Topics: Array, Binary Search, Depth-First Search, Breadth-First Search, Union-Find, Minimax, Heap (Priority Queue), Matrix, Dijkstra's Algorithm
# Runtime: 71 ms (beats 10.22%) | Memory: 19.5 MB (beats 95.7%)
# Solved in 3 min
# Submitted: 2026-12-26 16:10
# https://leetcode.com/problems/swim-in-rising-water/

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        
        # # 1st Approach: Binary Search with DFS
        # # Perform binary search on the minimum time required to reach the last cell.
        # # Set lo as the value of the first cell and hi as the maximum value in the grid.
        # # For every mid, perform DFS to check if we can reach the last cell
        # # using only cells whose values are <= mid.
        # # If we can reach the destination, reduce hi to mid since we might
        # # be able to reach it with a smaller time.
        # # Otherwise, increase lo to mid + 1.
        # # TC: O(n * m * log(n * m))
        # # - Binary search performs O(log(n * m)) iterations because grid values
        # #   range from 0 to n * m - 1.
        # # - For each iteration, DFS can visit all n * m cells.
        # # - Therefore, the overall time complexity is O(n * m * log(n * m)).
        # # SC: O(n * m)
        # # - The visited array requires O(n * m) space.
        # # - The recursive DFS call stack can go up to O(n * m) in the worst case.
        # # - Therefore, the overall space complexity is O(n * m).

        # # Get the rows and cols of grid
        # n, m = len(grid), len(grid[0])

        # # Define the 4 directions
        # directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        # # Check if we can reach the last position within time mid
        # def reach(mid):

        #     vis = [[False for _ in range(m)] for _ in range(n)]

        #     # Function to perform DFS
        #     def dfs(r, c):

        #         # If we reached the last cell
        #         if r == n - 1 and c == m - 1:
        #             return True

        #         # Mark the current cell as visited
        #         vis[r][c] = True

        #         # Iterate over the 4 directions
        #         for dr, dc in directions:

        #             # Get the new row and col
        #             nr, nc = r + dr, c + dc

        #             # Check out of bounds, visited and grid value
        #             if (0 <= nr < n and 0 <= nc < m
        #                 and not vis[nr][nc] and grid[nr][nc] <= mid):

        #                 # Perform DFS on the next cell
        #                 if dfs(nr, nc):
        #                     return True

        #         # Return False if we cannot reach the last cell
        #         return False

        #     # Check if the first cell is <= mid and call DFS
        #     return grid[0][0] <= mid and dfs(0, 0)

        # # Perform binary search
        # def binary_search():

        #     # Set low as the first cell and high as the maximum grid value
        #     lo, hi = grid[0][0], max(max(row) for row in grid)

        #     # Iterate until lo = hi
        #     while lo < hi:

        #         # Get the mid
        #         mid = (lo + hi) // 2

        #         # If we can reach the destination, reduce hi to mid
        #         if reach(mid):
        #             hi = mid

        #         # Otherwise, increase lo to mid + 1
        #         else:
        #             lo = mid + 1

        #     # Return the minimum required time
        #     return lo

        # # Call binary search
        # return binary_search()


        # 2nd Approach: Binary Search with BFS
        # Perform binary search on the minimum time required to reach the last cell.
        # Set lo as the value of the first cell and hi as the maximum value in the grid.
        # For every mid, perform BFS to check if we can reach the last cell
        # using only cells whose values are <= mid.
        # If we can reach the destination, reduce hi to mid since we might
        # be able to reach it with a smaller time.
        # Otherwise, increase lo to mid + 1.
        # TC: O(n * m * log(n * m))
        # - Binary search performs O(log(n * m)) iterations because grid values
        #   range from 0 to n * m - 1.
        # - For each iteration, BFS can visit all n * m cells.
        # - Each cell explores at most 4 neighboring cells.
        # - Therefore, the overall time complexity is O(n * m * log(n * m)).
        # SC: O(n * m)
        # - The visited array requires O(n * m) space.
        # - The BFS queue can contain up to O(n * m) cells.
        # - Therefore, the overall space complexity is O(n * m).

        # Get the rows and cols of grid
        n, m = len(grid), len(grid[0])

        # Define the 4 directions
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        # Check if we can reach the last position within time mid
        def reach(mid):

            # Initialize visited array
            vis = [[False for _ in range(m)] for _ in range(n)]

            # Initialize BFS queue with the starting cell
            q = deque([(0, 0)])
            vis[0][0] = True

            # Check if the starting cell is accessible
            if grid[0][0] > mid:
                return False

            # Perform BFS
            while q:

                # Pop the leftmost cell
                r, c = q.popleft()

                # If we reached the last cell
                if r == n - 1 and c == m - 1:
                    return True

                # Iterate over the 4 directions
                for dr, dc in directions:

                    # Get the new row and col
                    nr, nc = r + dr, c + dc

                    # Check out of bounds, visited and grid value
                    if (0 <= nr < n and 0 <= nc < m
                        and not vis[nr][nc] and grid[nr][nc] <= mid):

                        # Mark the cell as visited
                        vis[nr][nc] = True

                        # Add the neighboring cell to the queue
                        q.append((nr, nc))

            # Return False if we cannot reach the last cell
            return False

        # Perform binary search
        def binary_search():

            # Set low as the first cell and high as the maximum grid value
            lo, hi = grid[0][0], max(max(row) for row in grid)

            # Iterate until lo = hi
            while lo < hi:

                # Get the mid
                mid = (lo + hi) // 2

                # If we can reach the destination, reduce hi to mid
                if reach(mid):
                    hi = mid

                # Otherwise, increase lo to mid + 1
                else:
                    lo = mid + 1

            # Return the minimum required time
            return lo

        # Call binary search
        return binary_search()
