# 2812. Find the Safest Path in a Grid  [Medium]
# Topics: Array, Binary Search, Breadth-First Search, Union-Find, Heap (Priority Queue), Matrix
# Runtime: 3721 ms (beats 36.46%) | Memory: 89 MB (beats 5.09%)
# Solved in 1 min
# Submitted: 2026-12-26 17:24
# https://leetcode.com/problems/find-the-safest-path-in-a-grid/

class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        
        # # 1st Approach: Multi-Source BFS + Binary Search + BFS
        # # First, perform multi-source BFS starting from all cells containing
        # # thieves to calculate the minimum distance of every cell from its
        # # nearest thief.
        # # Next, perform binary search on the possible safeness factor.
        # # For every mid, use BFS to check if we can reach the bottom-right
        # # cell while only visiting cells whose distance from the nearest
        # # thief is >= mid.
        # # If we can reach the destination, increase lo to mid + 1 since
        # # we might be able to achieve a higher safeness factor.
        # # Otherwise, decrease hi to mid - 1.
        # # TC: O(n * n * log n)
        # # - Multi-source BFS visits every cell at most once, taking O(n * n).
        # # - Binary search performs O(log n) iterations since the maximum
        # #   possible safeness factor is O(n).
        # # - Each BFS reachability check visits at most O(n * n) cells.
        # # - Therefore, the overall time complexity is O(n * n * log n).
        # # SC: O(n * n)
        # # - The distance array requires O(n * n) space.
        # # - The BFS queue requires O(n * n) space.
        # # - The visited array requires O(n * n) space.

        # n = len(grid)

        # # Define the 4 directions
        # directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        # # Initialize distance array
        # dist = [[float('inf') for _ in range(n)] for _ in range(n)]

        # q = deque()

        # # Add all thief positions to the queue
        # for r in range(n):
        #     for c in range(n):

        #         if grid[r][c] == 1:
        #             dist[r][c] = 0
        #             q.append((r, c))

        # # Perform multi-source BFS
        # while q:

        #     r, c = q.popleft()

        #     # Explore all 4 directions
        #     for dr, dc in directions:

        #         nr, nc = r + dr, c + dc

        #         # Check out of bounds and whether cell is visited
        #         if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == float('inf'):

        #             # Update distance from nearest thief
        #             dist[nr][nc] = dist[r][c] + 1

        #             # Add neighboring cell to queue
        #             q.append((nr, nc))

        # # Check if we can reach the destination with safeness factor mid
        # def reach(mid):

        #     vis = [[False for _ in range(n)] for _ in range(n)]

        #     # Initialize BFS queue with the starting cell
        #     q = deque([(0, 0)])

        #     vis[0][0] = True

        #     # Check if starting cell satisfies the safeness factor
        #     if dist[0][0] < mid:
        #         return False

        #     # Perform BFS
        #     while q:

        #         r, c = q.popleft()

        #         # If destination is reached
        #         if r == n - 1 and c == n - 1:
        #             return True

        #         # Explore all 4 directions
        #         for dr, dc in directions:

        #             nr, nc = r + dr, c + dc

        #             # Check bounds, visited and safeness factor
        #             if (0 <= nr < n and 0 <= nc < n
        #                 and not vis[nr][nc] and dist[nr][nc] >= mid):

        #                 # Mark cell as visited
        #                 vis[nr][nc] = True

        #                 # Add neighboring cell to queue
        #                 q.append((nr, nc))

        #     return False

        # # Perform binary search on the safeness factor
        # lo, hi = 0, 2 * n

        # while lo <= hi:

        #     mid = (lo + hi) // 2

        #     # If a path exists, try a higher safeness factor
        #     if reach(mid):
        #         lo = mid + 1

        #     # Otherwise, try a lower safeness factor
        #     else:
        #         hi = mid - 1

        # # Return the maximum possible safeness factor
        # return hi


        # 2nd Approach: Multi-Source BFS + DFS with Binary Search
        # First, perform multi-source BFS starting from all cells containing
        # thieves to calculate the minimum distance of every cell from its
        # nearest thief.
        # Next, perform binary search on the possible safeness factor.
        # For every mid, use DFS to check if we can reach the bottom-right
        # cell while only visiting cells whose distance from the nearest
        # thief is >= mid.
        # If we can reach the destination, increase lo to mid + 1 since
        # we might be able to achieve a higher safeness factor.
        # Otherwise, decrease hi to mid - 1.
        # TC: O(n * n * log n)
        # - Multi-source BFS visits every cell at most once, taking O(n * n).
        # - Binary search performs O(log n) iterations.
        # - Each DFS reachability check can visit all n * n cells.
        # - Therefore, the overall time complexity is O(n * n * log n).
        # SC: O(n * n)
        # - The distance matrix requires O(n * n) space.
        # - The visited matrix requires O(n * n) space.
        # - The BFS queue requires O(n * n) space.
        # - The recursive DFS call stack can require O(n * n) space.

        n = len(grid)

        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        # Initialize distance matrix
        dist = [[float('inf')] * n for _ in range(n)]

        q = deque()

        # Add all thief positions to the queue
        for r in range(n):
            for c in range(n):

                if grid[r][c] == 1:
                    dist[r][c] = 0
                    q.append((r, c))

        # Perform multi-source BFS
        while q:

            r, c = q.popleft()

            # Explore all 4 directions
            for dr, dc in directions:

                nr, nc = r + dr, c + dc

                # Check bounds and whether the cell is visited
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == float('inf'):

                    # Update distance from nearest thief
                    dist[nr][nc] = dist[r][c] + 1

                    # Add neighboring cell to queue
                    q.append((nr, nc))

        # Check if we can reach the destination with safeness factor mid
        def reach(mid):

            vis = [[False] * n for _ in range(n)]

            # Check if starting cell satisfies the safeness factor
            if dist[0][0] < mid:
                return False

            # DFS function
            def dfs(r, c):

                # If we reached the destination
                if r == n - 1 and c == n - 1:
                    return True

                # Mark current cell as visited
                vis[r][c] = True

                # Explore all 4 directions
                for dr, dc in directions:

                    nr, nc = r + dr, c + dc

                    # Check bounds, visited and safeness factor
                    if (0 <= nr < n and 0 <= nc < n
                        and not vis[nr][nc] and dist[nr][nc] >= mid):

                        # Perform DFS on neighboring cell
                        if dfs(nr, nc):
                            return True

                return False

            # Start DFS from the top-left cell
            return dfs(0, 0)

        # Perform binary search
        lo, hi = 0, 2 * (n - 1)

        while lo <= hi:

            mid = (lo + hi) // 2

            # If a path exists, try a higher safeness factor
            if reach(mid):
                lo = mid + 1

            # Otherwise, try a lower safeness factor
            else:
                hi = mid - 1

        # Return maximum possible safeness factor
        return hi
