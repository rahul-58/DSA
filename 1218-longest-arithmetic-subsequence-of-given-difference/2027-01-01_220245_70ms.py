# 1218. Longest Arithmetic Subsequence of Given Difference  [Medium]
# Topics: Array, Hash Table, Dynamic Programming
# Runtime: 70 ms (beats 48.05%) | Memory: 31.9 MB (beats 19.91%)
# Solved in 46 min
# Submitted: 2027-01-01 22:02
# https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference/

class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:

        # 1st Approach: Use Dynamic Programming with a Hash Map to find the longest
        # arithmetic subsequence with the given difference.
        # Traverse the array from left to right to maintain the relative order of elements.
        # Use a hash map to store the length of the longest arithmetic subsequence
        # ending at each number.
        # For every current number, calculate the previous number required to extend
        # the arithmetic subsequence by subtracting difference from the current number.
        # If the previous number exists in the hash map, extend the subsequence ending
        # at that number by adding the current number.
        # Otherwise, start a new arithmetic subsequence with the current number,
        # having a length of 1.
        # Update the hash map with the length of the longest arithmetic subsequence
        # ending at the current number.
        # Maintain the maximum subsequence length found throughout the traversal.
        # Since we process the array from left to right, the hash map only contains
        # previously processed elements, ensuring the relative order of elements
        # in the subsequence is maintained.
        # Return the maximum subsequence length.
        # TC: O(N)
        # - Initialize the hash map and maximum subsequence length: O(1).
        # - Traverse the array exactly once: O(N).
        # - Each hash map lookup and update takes O(1) average time.
        # - Overall time complexity: O(N).
        # SC: O(N)
        # - Hash map stores at most N distinct numbers.
        # - Overall auxiliary space is O(N).
        # where N = len(arr).

        # create a hash map to store the longest subsequence length ending at each number
        dp = {}

        # initialize the maximum subsequence length
        length = 0

        # iterate over the array from left to right
        for num in arr:

            # calculate the previous number required to extend the subsequence
            prev = num - difference

            # extend the existing subsequence or start a new subsequence
            dp[num] = dp.get(prev, 0) + 1

            # update the maximum subsequence length
            length = max(length, dp[num])

        # return the maximum subsequence length
        return length
