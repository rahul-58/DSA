# 1631. Path With Minimum Effort  [Medium]
# Topics: Array, Binary Search, Depth-First Search, Breadth-First Search, Union-Find, Heap (Priority Queue), Matrix, Dijkstra's Algorithm
# Runtime: 251 ms (beats 61.82%) | Memory: 21.3 MB (beats 41.64%)
# Solved in 15 min
# Submitted: 2027-01-01 15:58
# https://leetcode.com/problems/path-with-minimum-effort/

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:

        # # 1st Approach: Use DFS + Binary Search to find the minimum effort path.
        # # Treat every cell in the matrix as a node in a graph.
        # # Two cells are connected if they are adjacent in one of the four directions.
        # # The effort of a path is defined as the maximum absolute difference
        # # between the heights of two consecutive cells along that path.
        # # Instead of directly finding the minimum effort path, use Binary Search
        # # on the possible effort values.
        # # For every mid value, use DFS to check whether we can reach the
        # # bottom-right cell from the top-left cell.
        # # During DFS, only explore neighboring cells whose absolute height
        # # difference is less than or equal to the allowed effort (mid).
        # # If DFS reaches the destination, mid is a valid effort.
        # # Update the answer and search for a smaller effort.
        # # Otherwise, increase the allowed effort and search the right half.
        # # Return the minimum effort required to reach the destination.
        # # TC: O(m * n * log(diff))
        # # - Find minimum and maximum heights in the matrix: O(m * n).
        # # - Binary Search takes O(log(diff)) iterations.
        # # - Each DFS traversal visits every cell at most once: O(m * n).
        # # - Overall time complexity: O(m * n * log(diff)).
        # # SC: O(m * n)
        # # - Visited matrix requires O(m * n) space.
        # # - Recursive DFS stack requires O(m * n) space in the worst case.
        # # where m = number of rows, n = number of columns,
        # # and diff = maximum height - minimum height.

        # # get the number of rows and columns
        # m, n = len(heights), len(heights[0])

        # # find the minimum and maximum heights in the matrix
        # mi, ma = float('inf'), float('-inf')

        # # iterate over the matrix
        # for i in range(m):
        #     for j in range(n):

        #         # update the minimum and maximum heights
        #         mi = min(mi, heights[i][j])
        #         ma = max(ma, heights[i][j])

        # # initialize the minimum effort answer
        # ans = float('inf')

        # # traverse in four directions
        # directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # # Function to check whether we can reach the destination
        # # using the given maximum allowed effort
        # def dfs(row, col, val, visited):

        #     # check if the current cell is out of bounds
        #     if row < 0 or row >= m or col < 0 or col >= n:
        #         return False

        #     # mark the current cell as visited
        #     visited[row][col] = True

        #     # check if we have reached the bottom-right cell
        #     if row == m - 1 and col == n - 1:
        #         return True

        #     # explore the four neighboring directions
        #     for dr, dc in directions:

        #         # calculate the neighboring coordinates
        #         nr = row + dr
        #         nc = col + dc

        #         # check if the neighboring cell is inside the matrix
        #         # and has not been visited
        #         if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:

        #             # check if the absolute height difference is within
        #             # the allowed maximum effort
        #             if abs(heights[nr][nc] - heights[row][col]) <= val:

        #                 # recursively explore the neighboring cell
        #                 if dfs(nr, nc, val, visited):
        #                     return True

        #     # return False if the destination cannot be reached
        #     return False

        # # apply binary search on the possible effort range
        # left = 0
        # right = ma - mi

        # # perform binary search
        # while left <= right:

        #     # calculate the middle effort
        #     mid = (left + right) // 2

        #     # initialize the visited matrix for the current DFS traversal
        #     visited = [[False] * n for _ in range(m)]

        #     # check if the destination can be reached with the current effort
        #     if dfs(0, 0, mid, visited):

        #         # update the minimum possible effort
        #         ans = mid

        #         # search for a smaller effort in the left half
        #         right = mid - 1

        #     else:

        #         # increase the allowed effort and search the right half
        #         left = mid + 1

        # # return the minimum effort required to reach the destination
        # return ans


        # from collections import deque

        # # 2nd Approach: Use BFS + Binary Search to find the minimum effort path.
        # # Treat every cell in the matrix as a node in a graph.
        # # Two cells are connected if they are adjacent in one of the four directions.
        # # The effort of a path is defined as the maximum absolute difference
        # # between the heights of two consecutive cells along that path.
        # # Instead of directly finding the minimum effort path, use Binary Search
        # # on the possible effort values.
        # # For every mid value, use BFS to check whether we can reach the
        # # bottom-right cell from the top-left cell.
        # # During BFS, only explore neighboring cells whose absolute height
        # # difference is less than or equal to the allowed effort (mid).
        # # Initially, add the top-left cell to the queue and mark it as visited.
        # # Process the queue using BFS, exploring all valid neighboring cells.
        # # If BFS reaches the bottom-right cell, mid is a valid effort.
        # # Update the answer and search for a smaller effort.
        # # Otherwise, increase the allowed effort and search the right half.
        # # Return the minimum effort required to reach the destination.
        # # TC: O(m * n * log(diff))
        # # - Find minimum and maximum heights in the matrix: O(m * n).
        # # - Binary Search takes O(log(diff)) iterations.
        # # - Each BFS traversal visits every cell at most once: O(m * n).
        # # - Overall time complexity: O(m * n * log(diff)).
        # # SC: O(m * n)
        # # - Visited matrix requires O(m * n) space.
        # # - BFS queue can hold up to O(m * n) cells.
        # # where m = number of rows, n = number of columns,
        # # and diff = maximum height - minimum height.

        # # get the number of rows and columns
        # m, n = len(heights), len(heights[0])

        # # find the minimum and maximum heights in the matrix
        # mi, ma = float('inf'), float('-inf')

        # # iterate over the matrix
        # for i in range(m):
        #     for j in range(n):

        #         # update the minimum and maximum heights
        #         mi = min(mi, heights[i][j])
        #         ma = max(ma, heights[i][j])

        # # initialize the minimum effort answer
        # ans = float('inf')

        # # traverse in four directions
        # directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # # Function to check whether we can reach the destination
        # # using the given maximum allowed effort
        # def bfs(val):

        #     # create a deque to perform BFS
        #     q = deque()

        #     # initialize the visited matrix
        #     visited = [[False] * n for _ in range(m)]

        #     # add the top-left cell to the queue
        #     q.append((0, 0))

        #     # mark the starting cell as visited
        #     visited[0][0] = True

        #     # perform BFS until the queue becomes empty
        #     while q:

        #         # remove the leftmost cell from the queue
        #         row, col = q.popleft()

        #         # check if we reached the bottom-right cell
        #         if row == m - 1 and col == n - 1:
        #             return True

        #         # explore the four neighboring directions
        #         for dr, dc in directions:

        #             # calculate the neighboring coordinates
        #             nr = row + dr
        #             nc = col + dc

        #             # check if the neighboring cell is inside the matrix
        #             # and has not been visited
        #             if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:

        #                 # check if the absolute height difference is within
        #                 # the allowed maximum effort
        #                 if abs(heights[nr][nc] - heights[row][col]) <= val:

        #                     # mark the neighboring cell as visited
        #                     visited[nr][nc] = True

        #                     # add the neighboring cell to the queue
        #                     q.append((nr, nc))

        #     # return False if the destination cannot be reached
        #     return False

        # # apply binary search on the possible effort range
        # left = 0
        # right = ma - mi

        # # perform binary search
        # while left <= right:

        #     # calculate the middle effort
        #     mid = (left + right) // 2

        #     # check if the destination can be reached with the current effort
        #     if bfs(mid):

        #         # update the minimum possible effort
        #         ans = mid

        #         # search for a smaller effort in the left half
        #         right = mid - 1

        #     else:

        #         # increase the allowed effort and search the right half
        #         left = mid + 1

        # # return the minimum effort required to reach the destination
        # return ans


        import heapq

        # 3rd Approach: Use Dijkstra's Algorithm with a Min Heap to find
        # the minimum effort required to reach the bottom-right cell.
        # Treat every cell in the matrix as a node in a weighted graph.
        # Two cells are connected if they are adjacent in one of the four directions.
        # The edge weight between two adjacent cells is the absolute difference
        # between their heights.
        # Unlike traditional Dijkstra, the cost of a path is the maximum edge
        # weight encountered along that path rather than the sum of edge weights.
        # Maintain a dist matrix to store the minimum effort required to reach
        # each cell from the top-left cell.
        # Initially, set the distance of every cell to infinity and set the
        # distance of the source cell (0, 0) to 0.
        # Store (effort, (row, col)) in the min heap to always process the cell
        # with the minimum effort first.
        # Remove the cell with the minimum effort from the heap.
        # If the current cell is the bottom-right cell, return its effort
        # because Dijkstra guarantees that we have found the minimum effort path.
        # Otherwise, explore all four neighboring cells.
        # Calculate the new effort as the maximum of the current path effort
        # and the absolute height difference between the current and neighboring cells.
        # If the new effort is smaller than the previously recorded effort
        # for the neighboring cell, update its distance and push it into the heap.
        # Continue until the destination is reached.
        # TC: O(E log V)
        # - Initialize the distance matrix: O(V).
        # - Each vertex can be processed and each edge can be relaxed.
        # - Heap operations take O(log V) time.
        # - Overall time complexity: O(E log V).
        # SC: O(V + E)
        # - Distance matrix requires O(V) space.
        # - Min heap requires O(E) space in the worst case.
        # where V = m * n and E = 4 * m * n (each cell has at most 4 edges).

        # get the number of rows and columns
        row, col = len(heights), len(heights[0])

        # initialize the distance matrix with infinity
        dist = [[float('inf')] * col for _ in range(row)]

        # set the distance of the source cell to 0
        dist[0][0] = 0

        # create a min heap to store (effort, (row, col))
        hp = []

        # add the source cell to the heap
        heapq.heappush(hp, (0, (0, 0)))

        # traverse in four directions
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # perform Dijkstra until the heap becomes empty
        while hp:

            # remove the cell with the minimum effort from the heap
            d, (r, c) = heapq.heappop(hp)

            # skip the cell if we have already found a better effort
            if d > dist[r][c]:
                continue

            # check if we reached the bottom-right cell
            if r == row - 1 and c == col - 1:
                return d

            # explore the four neighboring directions
            for dr, dc in directions:

                # calculate the neighboring coordinates
                nr, nc = r + dr, c + dc

                # check if the neighboring cell is inside the matrix
                if 0 <= nr < row and 0 <= nc < col:

                    # calculate the new effort as the maximum of the current
                    # path effort and the absolute height difference
                    newEffort = max(
                        d,
                        abs(heights[r][c] - heights[nr][nc])
                    )

                    # check if the new effort is smaller than the previously recorded effort
                    if newEffort < dist[nr][nc]:

                        # update the minimum effort required to reach the neighboring cell
                        dist[nr][nc] = newEffort

                        # add the neighboring cell to the min heap
                        heapq.heappush(hp, (newEffort, (nr, nc)))

        # return 0 if the destination cannot be reached
        return 0
