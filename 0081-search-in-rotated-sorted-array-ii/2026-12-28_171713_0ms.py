# 81. Search in Rotated Sorted Array II  [Medium]
# Topics: Array, Binary Search
# Runtime: 0 ms (beats 100%) | Memory: 19.5 MB (beats 74.88%)
# Solved in 7 min
# Submitted: 2026-12-28 17:17
# https://leetcode.com/problems/search-in-rotated-sorted-array-ii/

class Solution:
    def search(self, nums: List[int], target: int) -> bool:

        # 1st Approach: Use Modified Binary Search to search for a target
        # in a rotated sorted array containing duplicates.
        # A rotated sorted array consists of two sorted portions.
        # Initialize two pointers, left and right, to represent the search space.
        # Calculate the middle index and check if the target is found.
        # If the left, middle, and right elements are equal, we cannot determine
        # which half is sorted because duplicates make the comparison ambiguous.
        # In this case, shrink the search space by incrementing left and
        # decrementing right.
        # Otherwise, determine which half of the array is sorted.
        # If the left half is sorted, check whether the target lies within
        # the range of the left half.
        # If yes, eliminate the right half.
        # Otherwise, eliminate the left half.
        # If the right half is sorted, check whether the target lies within
        # the range of the right half.
        # If yes, eliminate the left half.
        # Otherwise, eliminate the right half.
        # Repeat until the target is found or the search space becomes empty.
        # If the target is found, return True. Otherwise, return False.
        # TC: O(log n) average case, O(n) worst case.
        # - Each iteration normally eliminates approximately half the search space.
        # - When duplicates make it impossible to identify the sorted half,
        #   both pointers are moved inward by one position.
        # - In the worst case, duplicates can force us to examine every element.
        # - Overall time complexity: O(n) worst case.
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

                # return True because the target exists
                return True

            # handle duplicates when left, middle, and right are equal
            if nums[left] == nums[mid] == nums[right]:

                # shrink the search space from both ends
                left += 1
                right -= 1

            # check if the left half is sorted
            elif nums[left] <= nums[mid]:

                # check if the target lies within the sorted left half
                if nums[left] <= target < nums[mid]:

                    # eliminate the right half
                    right = mid - 1

                else:

                    # eliminate the left half
                    left = mid + 1

            # otherwise, the right half must be sorted
            else:

                # check if the target lies within the sorted right half
                if nums[mid] < target <= nums[right]:

                    # eliminate the left half
                    left = mid + 1

                else:

                    # eliminate the right half
                    right = mid - 1

        # target was not found in the rotated sorted array
        return False
