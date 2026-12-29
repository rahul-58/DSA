# 33. Search in Rotated Sorted Array  [Medium]
# Topics: Array, Binary Search
# Runtime: 0 ms (beats 100%) | Memory: 19.3 MB (beats 81.25%)
# Submitted: 2026-12-28 17:12
# https://leetcode.com/problems/search-in-rotated-sorted-array/

class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # 1st Approach: Use Modified Binary Search to search for a target
        # in a rotated sorted array.
        # A rotated sorted array consists of two sorted portions.
        # Initialize two pointers, left and right, to represent the search space.
        # Calculate the middle index and check if the target is found.
        # If the target is not found, determine which half of the array is sorted.
        # If the left half is sorted, check whether the target lies within
        # the range of the left half.
        # If yes, eliminate the right half by updating right = mid - 1.
        # Otherwise, eliminate the left half by updating left = mid + 1.
        # If the right half is sorted, check whether the target lies within
        # the range of the right half.
        # If yes, eliminate the left half by updating left = mid + 1.
        # Otherwise, eliminate the right half by updating right = mid - 1.
        # Repeat the process until the target is found or the search space
        # becomes empty.
        # If the target is found, return its index. Otherwise, return -1.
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

        # perform modified binary search while the search space is valid
        while left <= right:

            # calculate the middle index
            mid = (left + right) // 2

            # check if the target is found
            if nums[mid] == target:

                # return the index of the target
                return mid

            # check if the left half is sorted
            if nums[left] <= nums[mid]:

                # check if the target lies within the sorted left half
                if nums[left] <= target <= nums[mid]:

                    # eliminate the right half
                    right = mid - 1

                else:

                    # target is not in the sorted left half, so eliminate it
                    left = mid + 1

            # otherwise, the right half must be sorted
            else:

                # check if the target lies within the sorted right half
                if nums[mid] <= target <= nums[right]:

                    # eliminate the left half
                    left = mid + 1

                else:

                    # target is not in the sorted right half, so eliminate it
                    right = mid - 1

        # target was not found in the rotated sorted array
        return -1
