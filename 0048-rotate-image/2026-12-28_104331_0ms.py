# 48. Rotate Image  [Medium]
# Topics: Array, Math, Matrix
# Runtime: 0 ms (beats 100%) | Memory: 19.3 MB (beats 6.21%)
# Solved in 13 min
# Submitted: 2026-12-28 10:43
# https://leetcode.com/problems/rotate-image/

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        
        # # 1st Approach: Brute Force - Use a temporary matrix to rotate
        # # the original matrix 90 degrees clockwise.
        # # The first row of the original matrix becomes the last column
        # # of the rotated matrix.
        # # The second row becomes the second-last column, and so on.
        # # Create a temporary matrix of the same dimensions as the original matrix.
        # # Traverse every element of the original matrix.
        # # Place matrix[i][j] at res[j][rows - i - 1].
        # # This moves each element to its correct position after 90-degree
        # # clockwise rotation.
        # # Once the rotated matrix is ready, copy all elements from the
        # # temporary matrix back into the original matrix.
        # # TC: O(n^2)
        # # - Initialize the temporary matrix: O(n^2).
        # # - Traverse the original matrix and populate the temporary matrix: O(n^2).
        # # - Copy the temporary matrix back into the original matrix: O(n^2).
        # # - Overall time complexity: O(n^2).
        # # SC: O(n^2)
        # # - Temporary matrix requires O(n^2) additional space.
        # # - Overall auxiliary space is O(n^2).
        # # where n = number of rows = number of columns.

        # # get the number of rows
        # rows = len(matrix)

        # # get the number of columns
        # cols = len(matrix[0])

        # # create a temporary matrix to store the rotated matrix
        # res = [[0 for column in range(cols)] for row in range(rows)]

        # # traverse every element of the original matrix
        # for i in range(rows):
        #     for j in range(cols):

        #         # place the current element at its rotated position
        #         # the row index becomes the column index
        #         # the column index is reversed using rows - i - 1
        #         res[j][rows - i - 1] = matrix[i][j]

        # # copy the rotated matrix back into the original matrix
        # for i in range(rows):
        #     for j in range(cols):

        #         # update the original matrix with the rotated element
        #         matrix[i][j] = res[i][j]


        # 2nd Approach: Space Optimized
        # Optimal Approach - Transpose the matrix and then
        # reverse each row to rotate the matrix 90 degrees clockwise.
        # First, transpose the matrix by swapping matrix[i][j] with matrix[j][i].
        # Transposing converts rows into columns.
        # Next, reverse each row to obtain the 90-degree clockwise rotation.
        # Perform both operations in-place without using extra space.
        # TC: O(n^2)
        # - Transpose the matrix: O(n^2).
        # - Reverse each row: O(n^2).
        # - Overall time complexity: O(n^2).
        # SC: O(1)
        # - Transposition and row reversal are performed in-place.
        # - No additional matrix or data structure is required.
        # - Overall auxiliary space is O(1).
        # where n = number of rows = number of columns.

        # get the number of rows
        rows = len(matrix)

        # get the number of columns
        cols = len(matrix[0])

        # transpose the matrix by swapping elements across the main diagonal
        for i in range(rows):
            for j in range(i):

                # swap matrix[i][j] with matrix[j][i]
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # reverse each row to complete the 90-degree clockwise rotation
        for i in range(rows):

            # reverse the current row in-place
            matrix[i].reverse()
