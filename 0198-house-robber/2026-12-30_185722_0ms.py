# 198. House Robber  [Medium]
# Topics: Array, Dynamic Programming
# Runtime: 0 ms (beats 100%) | Memory: 19.2 MB (beats 27.24%)
# after 1 failed attempt
# Submitted: 2026-12-30 18:57
# https://leetcode.com/problems/house-robber/

class Solution:
    def rob(self, nums: list[int]) -> int:
        
        # 1st Approach: Use Dynamic Programming (Bottom-Up Tabulation) to find
        # the maximum amount of money that can be robbed without robbing
        # two adjacent houses.
        # Treat each house as a state in the DP array.
        # Define dp[i] as the maximum amount of money that can be robbed
        # from houses 0 to i without robbing two adjacent houses.
        # Initialize dp[0] with nums[0] because there is only one house.
        # Initialize dp[1] with max(nums[0], nums[1]) because we can rob
        # either the first or the second house, but not both.
        # For every subsequent house i, we have two choices:
        # 1. Skip the current house and keep the maximum amount from dp[i - 1].
        # 2. Rob the current house and add nums[i] to dp[i - 2],
        #    because the previous house cannot be robbed.
        # Choose the maximum of these two choices and store it in dp[i].
        # After processing all houses, dp[n - 1] contains the maximum amount
        # of money that can be robbed.
        # TC: O(n)
        # - Initialize the DP array: O(n).
        # - Initialize the first two DP states: O(1).
        # - Iterate through the remaining houses: O(n).
        # - Each DP state is calculated in O(1) time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - DP array requires O(n) space.
        # - No additional data structures are used.
        # - Overall auxiliary space is O(n).
        # where n = len(nums).

        # get the number of houses
        n = len(nums)

        # Edge Case: if there is only 1 house, rob it
        if(n == 1):
            return nums[0]

        # initialize the DP array to store the maximum money robbed up to each house
        dp = [0] * n

        # initialize the first DP state with the money from the first house
        dp[0] = nums[0]

        # initialize the second DP state by choosing the house with more money
        dp[1] = max(nums[0], nums[1])

        # iterate over the remaining houses starting from index 2
        for i in range(2, n):

            # choose between skipping the current house or robbing the current house
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])

        # return the maximum amount of money that can be robbed
        return dp[n - 1]
