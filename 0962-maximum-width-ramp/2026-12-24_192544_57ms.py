# 962. Maximum Width Ramp  [Medium]
# Topics: Array, Two Pointers, Stack, Monotonic Stack
# Runtime: 57 ms (beats 24.3%) | Memory: 26.5 MB (beats 91.09%)
# Solved in 308 min
# Submitted: 2026-12-24 19:25
# https://leetcode.com/problems/maximum-width-ramp/

class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        
        # # 1st Approach: Use a monotonic decreasing stack to maintain candidate
        # # starting indices for a valid ramp.
        # # Pass 1: Iterate from left to right and build a stack of indices
        # # whose corresponding values are strictly decreasing.
        # # We only push an index if its value is smaller than the value at
        # # the stack top.
        # # This ensures that we discard starting indices that are not useful.
        # # If an earlier index has a smaller or equal value, a later index
        # # cannot provide a better starting position.
        # # Pass 2: Iterate from right to left to find the rightmost valid
        # # endpoint for each candidate starting index.
        # # If nums[stack[-1]] <= nums[j], we have found a valid ramp.
        # # Since we are scanning from right to left, this is the rightmost
        # # possible endpoint for that starting index.
        # # Update the maximum width and pop the starting index because
        # # we don't need to consider it again.
        # # TC: O(n), SC: O(n)

        # n = len(nums)

        # st = []

        # # Pass 1: Build candidate starting indices
        # # Maintain indices with strictly decreasing corresponding values
        # for i in range(n):

        #     # Push the index if the stack is empty or its value is
        #     # smaller than the value at the stack top
        #     if not st or nums[i] < nums[st[-1]]:
        #         st.append(i)

        # maxi = 0

        # # Pass 2: Find the maximum width ramp
        # # Iterate from right to left to find the rightmost valid endpoint
        # for j in range(n - 1, -1, -1):

        #     # Check whether the current index forms a valid ramp
        #     # with the candidate starting index at the stack top
        #     while st and nums[st[-1]] <= nums[j]:

        #         # Get the candidate starting index
        #         i = st.pop()

        #         # Update the maximum width
        #         maxi = max(maxi, j - i)

        # # Return the maximum width ramp
        # return maxi


        # # 2nd Approach: Use prefix minimum and suffix maximum arrays.
        # # prefix_min[i] stores the minimum value from index 0 to i.
        # # suffix_max[j] stores the maximum value from index j to n-1.
        # # If prefix_min[i] <= suffix_max[j], a valid ramp exists
        # # between some index <= i and some index >= j.
        # # Use two pointers to maximize the width.
        # # TC: O(n), SC: O(n)

        # n = len(nums)

        # prefix_min = [0] * n
        # suffix_max = [0] * n

        # prefix_min[0] = nums[0]
        # suffix_max[n - 1] = nums[n - 1]

        # # Build prefix minimum array
        # for i in range(1, n):
        #     prefix_min[i] = min(prefix_min[i - 1], nums[i])

        # # Build suffix maximum array
        # for i in range(n - 2, -1, -1):
        #     suffix_max[i] = max(suffix_max[i + 1], nums[i])

        # i = j = 0
        # maxi = 0

        # # Find maximum width using two pointers
        # while i < n and j < n:

        #     if prefix_min[i] <= suffix_max[j]:
        #         maxi = max(maxi, j - i)
        #         j += 1

        #     else:
        #         i += 1

        # return maxi


        # 3rd Approach: Sort indices based on their corresponding values.
        # Process indices in increasing order of values so that all
        # previously processed indices have values <= current value.
        # Maintain the minimum index encountered so far.
        # This minimum index acts as the best possible starting index
        # for the current index because it produces the maximum width.
        # For every index, calculate the width using the minimum index
        # encountered so far and update the maximum width.
        # TC: O(n log n), SC: O(n)

        n = len(nums)

        # Sort indices based on their corresponding values
        indices = sorted(range(n), key=lambda i: nums[i])

        min_idx = n
        maxi = 0

        # Iterate over indices in increasing order of values
        for i in indices:

            # Calculate the width using the smallest index encountered
            # so far. Previously processed values are <= nums[i].
            maxi = max(maxi, i - min_idx)

            # Update the minimum index encountered so far
            min_idx = min(min_idx, i)

        # Return the maximum width ramp
        return maxi
