# 986. Interval List Intersections  [Medium]
# Topics: Array, Two Pointers, Sweep Line
# Runtime: 4 ms (beats 68.01%) | Memory: 20.1 MB (beats 17.97%)
# Submitted: 2026-12-27 17:19
# https://leetcode.com/problems/interval-list-intersections/

class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        
        # Approach: Use Two Pointers to find the intersections between
        # the two sorted interval lists.
        # Calculate the intersection using the maximum start time and
        # minimum end time of the current intervals.
        # If the start time is <= the end time, an intersection exists.
        # Move the pointer of the interval that ends first because it
        # cannot overlap with any future interval in the other list.
        # TC: O(n + m), SC: O(1) auxiliary space (excluding the output).

        res = []

        n = len(firstList)
        m = len(secondList)

        # Initialize two pointers for both interval lists
        i = j = 0

        # Iterate while both pointers are within their respective lists
        while i < n and j < m:

            # Calculate the intersection boundaries
            st = max(firstList[i][0], secondList[j][0])
            end = min(firstList[i][1], secondList[j][1])

            # Check if an intersection exists
            if st <= end:
                res.append([st, end])

            # Move the pointer of the interval that ends first
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1

        # Return all interval intersections
        return res
