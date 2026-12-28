# 300. Longest Increasing Subsequence  [Medium]
# Topics: Array, Binary Search, Dynamic Programming, Longest Increasing Subsequence
# Runtime: 1247 ms (beats 49.7%) | Memory: 19.4 MB (beats 57.09%)
# Solved in 7 min
# Submitted: 2026-12-28 14:45
# https://leetcode.com/problems/longest-increasing-subsequence/

from bisect import bisect_left

class Solution:

    def lengthOfLIS(self, nums: List[int]) -> int:

        # n = len(nums)

        # # 2nd Approach: Use Binary Search + Greedy to find the length
        # # of the Longest Increasing Subsequence (LIS).
        # # Maintain a temporary array called lis that stores the smallest
        # # possible tail elements for increasing subsequences of different lengths.
        # # For every element in nums:
        # # 1. If the current element is greater than the last element in lis,
        # #    append it because we can extend the increasing subsequence.
        # # 2. Otherwise, use binary search to find the first element in lis
        # #    that is greater than or equal to the current element.
        # #    Replace that element with the current element to maintain
        # #    the smallest possible tail for that subsequence length.
        # # The lis array does not necessarily represent the actual LIS.
        # # However, its length represents the length of the LIS.
        # # Finally, return len(lis).
        # # TC: O(n log n)
        # # - Iterate over all n elements: O(n).
        # # - For every element, binary search takes O(log n).
        # # - Overall time complexity: O(n log n).
        # # SC: O(n)
        # # - The lis array can contain at most n elements.
        # # - Overall space complexity: O(n).

        # # create an array to maintain the smallest possible tail elements
        # lis = []

        # # iterate over every element in nums
        # for num in nums:

        #     # if the current element is greater than the last element,
        #     # extend the increasing subsequence
        #     if not lis or num > lis[-1]:
        #         lis.append(num)

        #     else:

        #         # find the first element greater than or equal to num
        #         idx = bisect_left(lis, num)

        #         # replace that element with the current element
        #         # to maintain the smallest possible tail
        #         lis[idx] = num

        # # return the length of the longest increasing subsequence
        # return len(lis)

        # # Ex Tracing: [10, 9, 2, 5, 3, 7, 101, 18]

        # # When we process 10: subseq = [10]
        # # When we process 9: Replace 10 with 9, so subseq = [9]
        # # When we process 2: Replace 9 with 2, so subseq = [2]
        # # When we process 5: Append 5, so subseq = [2, 5]
        # # When we process 3: Replace 5 with 3, so subseq = [2, 3]
        # # When we process 7: Append 7, so subseq = [2, 3, 7]
        # # When we process 101: Append 101, so subseq = [2, 3, 7, 101]
        # # When we process 18: Replace 101 with 18, so subseq = [2, 3, 7, 18]

        # # The final length of subseq represents the length of the LIS.
        # # Therefore, the length of the Longest Increasing Subsequence is 4.


        # 3rd Approach: 2nd approach is still the most optimal
        # Use Tabulation (Bottom-Up Dynamic Programming)
        # to find the length of the Longest Increasing Subsequence (LIS).
        # Create a DP array where dp[i] represents the length of the
        # longest increasing subsequence ending at index i.
        # Initially, every dp[i] is 1 because every individual element
        # can form an increasing subsequence of length 1.
        # For every index i, iterate over all previous indices j.
        # If nums[i] > nums[j], we can extend the increasing subsequence
        # ending at index j by including nums[i].
        # Update dp[i] with the maximum of its current value and dp[j] + 1.
        # Finally, return the maximum value in the DP array.
        # TC: O(n^2)
        # - Initialize the DP array: O(n).
        # - Outer loop iterates n times.
        # - Inner loop iterates over previous indices: O(n).
        # - Overall time complexity: O(n^2).
        # SC: O(n)
        # - DP array requires O(n) space.

        n = len(nums)

        # initialize the DP array with 1 because every element
        # can independently form an increasing subsequence of length 1
        dp = [1] * n

        # iterate over every element
        for i in range(n):

            # iterate over all previous elements
            for j in range(i):

                # if the current element is greater than the previous element,
                # we can extend the increasing subsequence ending at j
                if nums[i] > nums[j]:

                    # update the LIS length ending at index i
                    dp[i] = max(dp[i], 1 + dp[j])

        # return the maximum LIS length
        return max(dp) if dp else 0
