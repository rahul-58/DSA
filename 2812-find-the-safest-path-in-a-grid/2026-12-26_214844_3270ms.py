# 2812. Find the Safest Path in a Grid  [Medium]
# Topics: Array, Binary Search, Breadth-First Search, Union-Find, Heap (Priority Queue), Matrix
# Runtime: 3270 ms (beats 53.64%) | Memory: 80.8 MB (beats 5.09%)
# Solved in 6 min
# Submitted: 2026-12-26 21:48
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


        # # 2nd Approach: Multi-Source BFS + DFS with Binary Search
        # # First, perform multi-source BFS starting from all cells containing
        # # thieves to calculate the minimum distance of every cell from its
        # # nearest thief.
        # # Next, perform binary search on the possible safeness factor.
        # # For every mid, use DFS to check if we can reach the bottom-right
        # # cell while only visiting cells whose distance from the nearest
        # # thief is >= mid.
        # # If we can reach the destination, increase lo to mid + 1 since
        # # we might be able to achieve a higher safeness factor.
        # # Otherwise, decrease hi to mid - 1.
        # # TC: O(n * n * log n)
        # # - Multi-source BFS visits every cell at most once, taking O(n * n).
        # # - Binary search performs O(log n) iterations.
        # # - Each DFS reachability check can visit all n * n cells.
        # # - Therefore, the overall time complexity is O(n * n * log n).
        # # SC: O(n * n)
        # # - The distance matrix requires O(n * n) space.
        # # - The visited matrix requires O(n * n) space.
        # # - The BFS queue requires O(n * n) space.
        # # - The recursive DFS call stack can require O(n * n) space.

        # n = len(grid)

        # directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        # # Initialize distance matrix
        # dist = [[float('inf')] * n for _ in range(n)]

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

        #         # Check bounds and whether the cell is visited
        #         if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == float('inf'):

        #             # Update distance from nearest thief
        #             dist[nr][nc] = dist[r][c] + 1

        #             # Add neighboring cell to queue
        #             q.append((nr, nc))

        # # Check if we can reach the destination with safeness factor mid
        # def reach(mid):

        #     vis = [[False] * n for _ in range(n)]

        #     # Check if starting cell satisfies the safeness factor
        #     if dist[0][0] < mid:
        #         return False

        #     # DFS function
        #     def dfs(r, c):

        #         # If we reached the destination
        #         if r == n - 1 and c == n - 1:
        #             return True

        #         # Mark current cell as visited
        #         vis[r][c] = True

        #         # Explore all 4 directions
        #         for dr, dc in directions:

        #             nr, nc = r + dr, c + dc

        #             # Check bounds, visited and safeness factor
        #             if (0 <= nr < n and 0 <= nc < n
        #                 and not vis[nr][nc] and dist[nr][nc] >= mid):

        #                 # Perform DFS on neighboring cell
        #                 if dfs(nr, nc):
        #                     return True

        #         return False

        #     # Start DFS from the top-left cell
        #     return dfs(0, 0)

        # # Perform binary search
        # lo, hi = 0, 2 * (n - 1)

        # while lo <= hi:

        #     mid = (lo + hi) // 2

        #     # If a path exists, try a higher safeness factor
        #     if reach(mid):
        #         lo = mid + 1

        #     # Otherwise, try a lower safeness factor
        #     else:
        #         hi = mid - 1

        # # Return maximum possible safeness factor
        # return hi


        # # 3rd Approach: Multi-Source BFS + Dijkstra (Max Heap)
        # # First, perform multi-source BFS starting from all cells containing
        # # thieves to calculate the minimum distance of every cell from its
        # # nearest thief.
        # # Next, use Dijkstra with a max heap to find the path from the
        # # top-left cell to the bottom-right cell that maximizes the minimum
        # # distance from a thief along the path.
        # # We initialize the max heap with the safeness factor of the
        # # starting cell. At every iteration, pop the cell with the
        # # highest current safeness factor and explore its neighbors.
        # # The safeness factor of the neighboring cell is the minimum of
        # # the current path safeness and the distance of the neighboring
        # # cell from its nearest thief.
        # # TC: O(n * n * log(n * n))
        # # - Multi-source BFS visits every cell at most once, taking O(n * n).
        # # - Dijkstra processes at most n * n cells when using a visited array.
        # # - Each cell explores at most 4 neighboring cells.
        # # - Heap operations take O(log(n * n)) time.
        # # - Therefore, the overall time complexity is O(n * n * log(n * n)).
        # # SC: O(n * n)
        # # - The distance matrix requires O(n * n) space.
        # # - The BFS queue requires O(n * n) space.
        # # - The visited matrix requires O(n * n) space.
        # # - The max heap requires O(n * n) space.

        # n = len(grid)

        # directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        # # Initialize distance matrix
        # dist = [[float('inf')] * n for _ in range(n)]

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

        #         # Check bounds and whether the cell is visited
        #         if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == float('inf'):

        #             # Update distance from nearest thief
        #             dist[nr][nc] = dist[r][c] + 1

        #             # Add neighboring cell to queue
        #             q.append((nr, nc))

        # # Initialize visited array
        # vis = [[False] * n for _ in range(n)]

        # # Initialize max heap with (safeness factor, row, col)
        # hp = [(-dist[0][0], 0, 0)]

        # vis[0][0] = True

        # # Perform Dijkstra using max heap
        # while hp:

        #     # Pop the cell with the highest safeness factor
        #     safe, r, c = heapq.heappop(hp)

        #     safe = -safe

        #     # If destination is reached, return the safeness factor
        #     if r == n - 1 and c == n - 1:
        #         return safe

        #     # Explore all 4 directions
        #     for dr, dc in directions:

        #         nr, nc = r + dr, c + dc

        #         # Check bounds and whether the cell is visited
        #         if 0 <= nr < n and 0 <= nc < n and not vis[nr][nc]:

        #             # Mark neighboring cell as visited
        #             vis[nr][nc] = True

        #             # Calculate the new path safeness factor
        #             new_safe = min(safe, dist[nr][nc])

        #             # Add neighboring cell to max heap
        #             heapq.heappush(hp, (-new_safe, nr, nc))

        # return 0


        # 4th Approach: Multi-Source BFS + DSU (Union by Rank)
        # First, perform multi-source BFS starting from all cells containing
        # thieves to calculate the minimum distance of every cell from its
        # nearest thief.
        # Next, sort all cells in descending order of their safeness factor.
        # Activate cells from the highest safeness factor to the lowest.
        # For every activated cell, check its 4 neighboring cells.
        # If a neighboring cell is already activated, union both cells.
        # We use DSU with path compression and union by rank to efficiently
        # connect neighboring cells.
        # Once the top-left and bottom-right cells belong to the same
        # connected component, we have found the maximum possible safeness factor.
        # TC: O(n * n * log(n * n))
        # - Multi-source BFS visits every cell at most once, taking O(n * n).
        # - Sorting all n * n cells takes O(n * n * log(n * n)).
        # - Each cell performs at most 4 union operations.
        # - DSU operations take nearly O(1) amortized time with path
        #   compression and union by rank.
        # - Therefore, sorting dominates the overall time complexity.
        # SC: O(n * n)
        # - The distance matrix requires O(n * n) space.
        # - The BFS queue requires O(n * n) space.
        # - The sorted cells list requires O(n * n) space.
        # - The DSU parent and rank arrays require O(n * n) space.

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

        # Initialize DSU arrays
        parent = list(range(n * n))
        rank = [0] * (n * n)

        # Initialize visited array
        vis = [[False] * n for _ in range(n)]

        # Find function with path compression
        def find(x):

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        # Union function with union by rank
        def union(x, y):

            px = find(x)
            py = find(y)

            # If both nodes belong to the same component
            if px == py:
                return

            # Attach the tree with smaller rank under the tree with larger rank
            if rank[px] < rank[py]:
                parent[px] = py

            elif rank[px] > rank[py]:
                parent[py] = px

            # If ranks are equal, attach one tree and increment the rank
            else:
                parent[py] = px
                rank[px] += 1

        # Store cells as (safeness factor, row, col)
        cells = []

        for r in range(n):
            for c in range(n):
                cells.append((dist[r][c], r, c))

        # Sort cells in descending order of safeness factor
        cells.sort(reverse=True)

        # Get the IDs of source and destination
        src = 0
        dst = n * n - 1

        # Activate cells from highest safeness to lowest
        for safe, r, c in cells:

            # Mark current cell as active
            vis[r][c] = True

            # Get the ID of current cell
            curr = r * n + c

            # Explore all 4 directions
            for dr, dc in directions:

                nr, nc = r + dr, c + dc

                # Check bounds and whether neighboring cell is active
                if 0 <= nr < n and 0 <= nc < n and vis[nr][nc]:

                    # Get the ID of neighboring cell
                    nxt = nr * n + nc

                    # Union current cell with its neighbor
                    union(curr, nxt)

            # Check if source and destination are connected
            if find(src) == find(dst):
                return safe

        return 0
