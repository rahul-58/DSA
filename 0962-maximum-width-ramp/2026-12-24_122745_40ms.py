# 962. Maximum Width Ramp  [Medium]
# Topics: Array, Two Pointers, Stack, Monotonic Stack
# Runtime: 40 ms (beats 93.32%) | Memory: 28.1 MB (beats 23.19%)
# Solved in 73 min
# Submitted: 2026-12-24 12:27
# https://leetcode.com/problems/maximum-width-ramp/

class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        
        # Approach: Use a monotonic decreasing stack to maintain candidate
        # starting indices for a valid ramp.
        # Pass 1: Iterate from left to right and build a stack of indices
        # whose corresponding values are strictly decreasing.
        # We only push an index if its value is smaller than the value at
        # the stack top.
        # This ensures that we discard starting indices that are not useful.
        # If an earlier index has a smaller or equal value, a later index
        # cannot provide a better starting position.
        # Pass 2: Iterate from right to left to find the rightmost valid
        # endpoint for each candidate starting index.
        # If nums[stack[-1]] <= nums[j], we have found a valid ramp.
        # Since we are scanning from right to left, this is the rightmost
        # possible endpoint for that starting index.
        # Update the maximum width and pop the starting index because
        # we don't need to consider it again.
        # TC: O(n), SC: O(n)

        n = len(nums)

        st = []

        # Pass 1: Build candidate starting indices
        # Maintain indices with strictly decreasing corresponding values
        for i in range(n):

            # Push the index if the stack is empty or its value is
            # smaller than the value at the stack top
            if not st or nums[i] < nums[st[-1]]:
                st.append(i)

        maxi = 0

        # Pass 2: Find the maximum width ramp
        # Iterate from right to left to find the rightmost valid endpoint
        for j in range(n - 1, -1, -1):

            # Check whether the current index forms a valid ramp
            # with the candidate starting index at the stack top
            while st and nums[st[-1]] <= nums[j]:

                # Get the candidate starting index
                i = st.pop()

                # Update the maximum width
                maxi = max(maxi, j - i)

        # Return the maximum width ramp
        return maxi
