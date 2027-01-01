# 1631. Path With Minimum Effort  [Medium]
# Topics: Array, Binary Search, Depth-First Search, Breadth-First Search, Union-Find, Heap (Priority Queue), Matrix, Dijkstra's Algorithm
# Runtime: 1189 ms (beats 9.92%) | Memory: 20.7 MB (beats 74.39%)
# Solved in 2 min
# Submitted: 2027-01-01 15:42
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


        from collections import deque
        
        # 2nd Approach: Use BFS + Binary Search to find the minimum effort path.
        # Treat every cell in the matrix as a node in a graph.
        # Two cells are connected if they are adjacent in one of the four directions.
        # The effort of a path is defined as the maximum absolute difference
        # between the heights of two consecutive cells along that path.
        # Instead of directly finding the minimum effort path, use Binary Search
        # on the possible effort values.
        # For every mid value, use BFS to check whether we can reach the
        # bottom-right cell from the top-left cell.
        # During BFS, only explore neighboring cells whose absolute height
        # difference is less than or equal to the allowed effort (mid).
        # Initially, add the top-left cell to the queue and mark it as visited.
        # Process the queue using BFS, exploring all valid neighboring cells.
        # If BFS reaches the bottom-right cell, mid is a valid effort.
        # Update the answer and search for a smaller effort.
        # Otherwise, increase the allowed effort and search the right half.
        # Return the minimum effort required to reach the destination.
        # TC: O(m * n * log(diff))
        # - Find minimum and maximum heights in the matrix: O(m * n).
        # - Binary Search takes O(log(diff)) iterations.
        # - Each BFS traversal visits every cell at most once: O(m * n).
        # - Overall time complexity: O(m * n * log(diff)).
        # SC: O(m * n)
        # - Visited matrix requires O(m * n) space.
        # - BFS queue can hold up to O(m * n) cells.
        # where m = number of rows, n = number of columns,
        # and diff = maximum height - minimum height.

        # get the number of rows and columns
        m, n = len(heights), len(heights[0])

        # find the minimum and maximum heights in the matrix
        mi, ma = float('inf'), float('-inf')

        # iterate over the matrix
        for i in range(m):
            for j in range(n):

                # update the minimum and maximum heights
                mi = min(mi, heights[i][j])
                ma = max(ma, heights[i][j])

        # initialize the minimum effort answer
        ans = float('inf')

        # traverse in four directions
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Function to check whether we can reach the destination
        # using the given maximum allowed effort
        def bfs(val):

            # create a deque to perform BFS
            q = deque()

            # initialize the visited matrix
            visited = [[False] * n for _ in range(m)]

            # add the top-left cell to the queue
            q.append((0, 0))

            # mark the starting cell as visited
            visited[0][0] = True

            # perform BFS until the queue becomes empty
            while q:

                # remove the leftmost cell from the queue
                row, col = q.popleft()

                # check if we reached the bottom-right cell
                if row == m - 1 and col == n - 1:
                    return True

                # explore the four neighboring directions
                for dr, dc in directions:

                    # calculate the neighboring coordinates
                    nr = row + dr
                    nc = col + dc

                    # check if the neighboring cell is inside the matrix
                    # and has not been visited
                    if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:

                        # check if the absolute height difference is within
                        # the allowed maximum effort
                        if abs(heights[nr][nc] - heights[row][col]) <= val:

                            # mark the neighboring cell as visited
                            visited[nr][nc] = True

                            # add the neighboring cell to the queue
                            q.append((nr, nc))

            # return False if the destination cannot be reached
            return False

        # apply binary search on the possible effort range
        left = 0
        right = ma - mi

        # perform binary search
        while left <= right:

            # calculate the middle effort
            mid = (left + right) // 2

            # check if the destination can be reached with the current effort
            if bfs(mid):

                # update the minimum possible effort
                ans = mid

                # search for a smaller effort in the left half
                right = mid - 1

            else:

                # increase the allowed effort and search the right half
                left = mid + 1

        # return the minimum effort required to reach the destination
        return ans
