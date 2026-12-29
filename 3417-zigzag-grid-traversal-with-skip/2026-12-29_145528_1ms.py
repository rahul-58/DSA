# 3417. Zigzag Grid Traversal With Skip  [Easy]
# Topics: Array, Matrix, Simulation
# Runtime: 1 ms (beats 88.83%) | Memory: 19.4 MB (beats 46.19%)
# Solved in 9 min
# Submitted: 2026-12-29 14:55
# https://leetcode.com/problems/zigzag-grid-traversal-with-skip/

class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:

        # 1st Approach: Use Nested Loops to traverse the grid in a zigzag pattern.
        # Traverse the grid row by row.
        # For each row:
        # - If the row index is even, traverse from left to right.
        # - If the row index is odd, traverse from right to left.
        # Only include elements whose row index + column index is even.
        # This ensures that alternate elements are selected across the grid.
        # Append each selected element to the result.
        # Continue until all rows have been processed.
        # TC: O(m * n)
        # - Every element in the grid is visited exactly once: O(m * n).
        # - Checking the row and column indices takes O(1).
        # - Appending an element takes O(1) amortized time.
        # - Overall time complexity: O(m * n).
        # SC: O(1) auxiliary space
        # - Only a constant amount of additional space is used.
        # - Result array stores up to O(m * n) elements.
        # Overall space complexity including the result: O(m * n).
        # where m = number of rows and n = number of columns.

        # initialize the result list to store the zigzag traversal
        res = []

        # calculate the number of rows and columns in the grid
        m, n = len(grid), len(grid[0])

        # traverse the grid row by row
        for i in range(m):

            # traverse from left to right for even-indexed rows
            if i % 2 == 0:

                # iterate over columns from left to right
                for j in range(n):

                    # include the element if the sum of row and column indices is even
                    if (i + j) % 2 == 0:
                        res.append(grid[i][j])

            # traverse from right to left for odd-indexed rows
            else:

                # iterate over columns from right to left
                for j in range(n - 1, -1, -1):

                    # include the element if the sum of row and column indices is even
                    if (i + j) % 2 == 0:
                        res.append(grid[i][j])

        # return the zigzag traversal result
        return res
