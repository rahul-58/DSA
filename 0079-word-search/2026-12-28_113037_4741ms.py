# 79. Word Search  [Medium]
# Topics: Array, String, Backtracking, Depth-First Search, Matrix
# Runtime: 4741 ms (beats 62.97%) | Memory: 19.4 MB (beats 36.05%)
# Solved in 16 min
# Submitted: 2026-12-28 11:30
# https://leetcode.com/problems/word-search/

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        # Approach: Use DFS + Backtracking to find the given word in the grid.
        # Iterate over every cell in the board to find the starting character
        # of the word.
        # Whenever a cell matches the first character, start DFS from that cell.
        # In DFS, check whether the current cell is within the board boundaries
        # and whether its character matches the current character of the word.
        # If the current index reaches the length of the word, return True
        # because the entire word has been found.
        # Mark the current cell as visited by temporarily replacing its character
        # with '#', ensuring that the same cell is not visited more than once
        # in the current path.
        # Explore all four possible directions: up, down, left, and right.
        # Increment the word index by 1 when moving to the next cell.
        # If any DFS call successfully finds the complete word, return True.
        # After exploring all four directions, restore the original character
        # to backtrack and allow the cell to be used in other paths.
        # If no valid path is found after exploring all starting cells,
        # return False.
        # TC: O(N * M * 3^L)
        # - Iterate over all cells to find the starting character: O(N * M).
        # - For each starting cell, DFS explores up to 4 directions initially.
        # - After the first move, at most 3 directions are explored because
        #   we cannot revisit the previous cell.
        # - Maximum DFS exploration: O(4 * 3^(L - 1)).
        # - Overall time complexity: O(N * M * 3^L).
        # SC: O(L)
        # - Recursion stack can go up to L levels.
        # - Visited cells are marked in-place using '#'.
        # - No additional visited matrix is required.
        # - Overall auxiliary space is O(L).
        # where N = number of rows, M = number of columns,
        # and L = length of the word.

        # get the number of rows
        n = len(board)

        # get the number of columns
        m = len(board[0])

        # define DFS to search for the word starting from the current cell
        def dfs(i, j, index):

            # if the entire word has been found, return True
            if index == len(word):
                return True

            # check if the current position is out of bounds
            # or if the current character does not match the word[index]
            if (i < 0 or j < 0 or i >= n or j >= m or
                board[i][j] != word[index]):
                return False

            # store the original character before marking the cell as visited
            temp = board[i][j]

            # mark the current cell as visited to avoid revisiting it
            board[i][j] = '#'

            # explore all four possible directions
            # increment the index to search for the next character
            result = (
                dfs(i + 1, j, index + 1) or  # down
                dfs(i - 1, j, index + 1) or  # up
                dfs(i, j + 1, index + 1) or  # right
                dfs(i, j - 1, index + 1)     # left
            )

            # restore the original character to backtrack
            board[i][j] = temp

            # return whether the complete word was found
            return result

        # iterate over every cell in the board
        for i in range(n):
            for j in range(m):

                # check if the current cell matches the first character of the word
                if board[i][j] == word[0]:

                    # start DFS from the current cell
                    if dfs(i, j, 0):
                        return True

        # return False if the word cannot be found in the board
        return False
