# 174. Dungeon Game  [Hard]
# Topics: Array, Dynamic Programming, Matrix
# Runtime: 3 ms (beats 68.17%) | Memory: 20.4 MB (beats 16.3%)
# Solved in 48 min
# Submitted: 2026-12-28 13:01
# https://leetcode.com/problems/dungeon-game/

class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:

        # 1st Approach: Use Bottom-Up DP (Tabulation) to calculate the minimum
        # initial health required to reach the destination.
        # Start filling the DP matrix from bottom-right to top-left.
        # dp[r][c] represents the maximum health adjustment (health gain/loss)
        # that can be tolerated from cell (r, c) until reaching the destination,
        # assuming the required health at the destination is 1.
        # Since we need to minimize the health required, choose the path
        # with the maximum DP value between the bottom and right cells.
        # For the destination cell, store min(0, dungeon[r][c]).
        # For the last row, we can only move right.
        # For the last column, we can only move down.
        # For all other cells, choose max(bottom, right), add the current
        # dungeon value, and take min(0, result).
        # Taking min(0, result) ensures that we only store a health deficit
        # and never a positive value.
        # Finally, return abs(dp[0][0]) + 1 to calculate the minimum
        # initial health required.
        # TC: O(M * N)
        # - Iterate through every cell exactly once: O(M * N).
        # - Each cell performs constant-time operations: O(1).
        # - Overall time complexity: O(M * N).
        # SC: O(M * N)
        # - DP matrix requires O(M * N) space.
        # - Overall auxiliary space: O(M * N).
        # where M = number of rows and N = number of columns.

        # get the number of rows and columns
        rows, cols = len(dungeon), len(dungeon[0])

        # initialize the DP matrix
        dp = [[None] * cols for _ in range(rows)]

        # iterate through the matrix in reverse order
        for r in range(rows - 1, -1, -1):

            for c in range(cols - 1, -1, -1):

                # handle the destination cell
                if r == rows - 1 and c == cols - 1:
                    dp[r][c] = min(0, dungeon[r][c])

                # handle the last row: only move right
                elif r == rows - 1:
                    dp[r][c] = min(0, dungeon[r][c] + dp[r][c + 1])

                # handle the last column: only move down
                elif c == cols - 1:
                    dp[r][c] = min(0, dungeon[r][c] + dp[r + 1][c])

                # handle all other cells: choose the better path
                else:
                    dp[r][c] = min(
                        0,
                        dungeon[r][c] + max(dp[r + 1][c], dp[r][c + 1])
                    )

        # return the minimum initial health required
        return abs(dp[0][0]) + 1
