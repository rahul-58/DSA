# 128. Longest Consecutive Sequence  [Medium]
# Topics: Array, Hash Table, Union-Find
# Runtime: 67 ms (beats 16.1%) | Memory: 32.6 MB (beats 96.54%)
# Solved in 2 min
# Submitted: 2026-12-27 19:16
# https://leetcode.com/problems/longest-consecutive-sequence/

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # 1st Approach: Sort the array and iterate over it to find the longest
        # consecutive sequence.
        # After sorting, consecutive elements will appear next to each other.
        # Maintain a counter to track the length of the current consecutive sequence
        # and a variable to track the maximum consecutive sequence length.
        # If the current element is a duplicate of the previous element, skip it
        # because duplicates should not increase the sequence length.
        # If the current element is exactly one greater than the previous element,
        # increment the current sequence counter.
        # Otherwise, reset the counter to 1 because a new sequence starts.
        # Update the maximum sequence length at every iteration.
        # Return the maximum consecutive sequence length.
        # TC: O(n log n)
        # - Sorting the array takes O(n log n).
        # - Iterating over the sorted array takes O(n).
        # - Updating the current and maximum sequence lengths takes O(1).
        # - Overall time complexity: O(n log n).
        # SC: O(n)
        # - sorted(nums) creates a new sorted list requiring O(n) space.
        # - The remaining variables require O(1) space.
        # - Overall auxiliary space: O(n).

        # sort the array
        nums = sorted(nums)

        n = len(nums)

        # edge case: if the array is empty, return 0
        if n == 0:
            return 0

        # initialize the current consecutive sequence count
        cnt = 1

        # initialize the maximum consecutive sequence length
        mx = 1

        # iterate over the sorted array starting from the second element
        for i in range(1, n):

            # skip duplicates because they should not increase the sequence length
            if nums[i] == nums[i - 1]:
                continue

            # if the current element is consecutive to the previous element
            if nums[i] == nums[i - 1] + 1:

                # increment the current consecutive sequence count
                cnt += 1

            # if the elements are neither duplicates nor consecutive
            else:

                # reset the count because a new sequence starts
                cnt = 1

            # update the maximum consecutive sequence length
            mx = max(mx, cnt)

        # return the longest consecutive sequence length
        return mx
