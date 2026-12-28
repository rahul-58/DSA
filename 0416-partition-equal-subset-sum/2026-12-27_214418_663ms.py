# 416. Partition Equal Subset Sum  [Medium]
# Topics: Array, Dynamic Programming, Knapsack Problem, 0-1 Knapsack
# Runtime: 663 ms (beats 60.29%) | Memory: 19.1 MB (beats 81.62%)
# Solved in 124 min
# Submitted: 2026-12-27 21:44
# https://leetcode.com/problems/partition-equal-subset-sum/

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        
        # 1st Approach: Use 1D Dynamic Programming (0/1 Knapsack)
        # to determine whether the array can be partitioned into two subsets
        # having equal sums.
        # Calculate the sum of all elements in the array.
        # If the total sum is odd, return False because two subsets cannot
        # have equal integer sums.
        # If the total sum is even, the problem becomes finding a subset
        # whose sum equals total_sum // 2.
        # Initialize a DP array where dp[j] represents whether a subset
        # with sum j can be formed using the elements processed so far.
        # Initially, dp[0] is True because an empty subset always has sum 0.
        # Iterate through every number in the array.
        # For each number, traverse the DP array backwards from target to num.
        # If dp[j - num] is True, it means we can form sum j by including
        # the current number.
        # dp[j] is also True if sum j was already achievable without
        # including the current number.
        # Traverse backwards to ensure each number is used at most once,
        # following the 0/1 Knapsack approach.
        # Finally, return dp[target] to determine whether a subset
        # with the required target sum exists.
        # TC: O(n * target)
        # - Calculate the total sum: O(n).
        # - Initialize the DP array: O(target).
        # - Iterate through all n elements: O(n).
        # - For every element, traverse at most target positions: O(target).
        # - Overall time complexity: O(n * target).
        # SC: O(target)
        # - DP array requires O(target) space.
        # - Only a constant amount of additional space is used.
        # - Overall auxiliary space is O(target).
        # where n = len(nums) and target = sum(nums) // 2.

        # get the length of the array
        n = len(nums)

        # calculate the sum of all elements
        s = sum(nums)

        # if the total sum is odd, equal partitioning is not possible
        if s % 2 != 0:
            return False

        # calculate the target sum for each subset
        target = s // 2

        # initialize the DP array
        # dp[j] represents whether a subset with sum j can be formed
        dp = [False] * (target + 1)

        # an empty subset can always form sum 0
        dp[0] = True

        # iterate through every number in the array
        for num in nums:

            # traverse the DP array backwards to ensure each number
            # is used at most once
            for j in range(target, num - 1, -1):

                # sum j is possible if it was already achievable
                # or if sum (j - num) was achievable before including num
                dp[j] = dp[j] or dp[j - num]

        # return whether the target sum can be achieved
        return dp[target]
