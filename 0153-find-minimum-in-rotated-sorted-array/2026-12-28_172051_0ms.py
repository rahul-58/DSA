# 153. Find Minimum in Rotated Sorted Array  [Medium]
# Topics: Array, Binary Search
# Runtime: 0 ms (beats 100%) | Memory: 19.3 MB (beats 31.61%)
# Solved in 3 min
# Submitted: 2026-12-28 17:20
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

class Solution:
    def findMin(self, nums: List[int]) -> int:

        # 1st Approach: Use Modified Binary Search to find the minimum element
        # in a rotated sorted array.
        # A rotated sorted array consists of two sorted portions.
        # Initialize two pointers, left and right, to represent the search space.
        # Initialize a variable mi to infinity to keep track of the minimum element.
        # Calculate the middle index and determine which half of the array is sorted.
        # If the left half is sorted, its first element is the minimum of that half.
        # Update mi with the minimum of its current value and nums[left].
        # Since the left half is sorted, eliminate it and search the right half.
        # Otherwise, the right half must be sorted.
        # Update mi with the minimum of its current value and nums[mid].
        # Since the right half is sorted, eliminate it and search the left half.
        # Repeat until the search space becomes empty.
        # Finally, return mi, which contains the minimum element.
        # TC: O(log n)
        # - Each iteration eliminates approximately half of the search space.
        # - Binary search performs at most O(log n) iterations.
        # - Overall time complexity: O(log n).
        # SC: O(1)
        # - Only a constant number of variables are used.
        # - No additional data structures are required.
        # - Overall auxiliary space complexity: O(1).

        # initialize the left and right pointers
        left, right = 0, len(nums) - 1

        # initialize the minimum variable to infinity
        mi = float("inf")

        # perform binary search while the search space is valid
        while left <= right:

            # calculate the middle index
            mid = (left + right) // 2

            # check if the left half is sorted
            if nums[left] <= nums[mid]:

                # update the minimum using the first element of the sorted left half
                mi = min(mi, nums[left])

                # eliminate the left half and search the right half
                left = mid + 1

            # otherwise, the right half must be sorted
            else:

                # update the minimum using the first element of the sorted right half
                mi = min(mi, nums[mid])

                # eliminate the right half and search the left half
                right = mid - 1

        # return the minimum element
        return mi
