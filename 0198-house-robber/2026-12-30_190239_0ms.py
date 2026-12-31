# 198. House Robber  [Medium]
# Topics: Array, Dynamic Programming
# Runtime: 0 ms (beats 100%) | Memory: 19.1 MB (beats 60.37%)
# Solved in 5 min
# Submitted: 2026-12-30 19:02
# https://leetcode.com/problems/house-robber/

class Solution:
    def rob(self, nums: list[int]) -> int:
        
        # # 1st Approach: Use Dynamic Programming (Bottom-Up Tabulation) to find
        # # the maximum amount of money that can be robbed without robbing
        # # two adjacent houses.
        # # Treat each house as a state in the DP array.
        # # Define dp[i] as the maximum amount of money that can be robbed
        # # from houses 0 to i without robbing two adjacent houses.
        # # Initialize dp[0] with nums[0] because there is only one house.
        # # Initialize dp[1] with max(nums[0], nums[1]) because we can rob
        # # either the first or the second house, but not both.
        # # For every subsequent house i, we have two choices:
        # # 1. Skip the current house and keep the maximum amount from dp[i - 1].
        # # 2. Rob the current house and add nums[i] to dp[i - 2],
        # #    because the previous house cannot be robbed.
        # # Choose the maximum of these two choices and store it in dp[i].
        # # After processing all houses, dp[n - 1] contains the maximum amount
        # # of money that can be robbed.
        # # TC: O(n)
        # # - Initialize the DP array: O(n).
        # # - Initialize the first two DP states: O(1).
        # # - Iterate through the remaining houses: O(n).
        # # - Each DP state is calculated in O(1) time.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - DP array requires O(n) space.
        # # - No additional data structures are used.
        # # - Overall auxiliary space is O(n).
        # # where n = len(nums).

        # # get the number of houses
        # n = len(nums)

        # # Edge Case: if there is only 1 house, rob it
        # if(n == 1):
        #     return nums[0]

        # # initialize the DP array to store the maximum money robbed up to each house
        # dp = [0] * n

        # # initialize the first DP state with the money from the first house
        # dp[0] = nums[0]

        # # initialize the second DP state by choosing the house with more money
        # dp[1] = max(nums[0], nums[1])

        # # iterate over the remaining houses starting from index 2
        # for i in range(2, n):

        #     # choose between skipping the current house or robbing the current house
        #     dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])

        # # return the maximum amount of money that can be robbed
        # return dp[n - 1]


        # 2nd Approach: Use Dynamic Programming with Space Optimization to find
        # the maximum amount of money that can be robbed without robbing
        # two adjacent houses.
        # Instead of maintaining a DP array, use two variables to store the
        # previous two DP states.
        # Define prev as the maximum amount of money that can be robbed
        # up to the previous house.
        # Define prev2 as the maximum amount of money that can be robbed
        # up to the house before the previous house.
        # Initially, prev = nums[0] because the first house is the only option.
        # Initialize prev2 = 0 because there are no houses before the first house.
        # Iterate over the remaining houses starting from index 1.
        # For every house i, we have two choices:
        # 1. Pick the current house and add its money to prev2 because the
        #    adjacent previous house cannot be robbed.
        # 2. Skip the current house and keep the maximum amount stored in prev.
        # Choose the maximum of these two choices as the current DP state.
        # Update prev2 and prev to maintain the previous two DP states.
        # After processing all houses, prev contains the maximum amount
        # of money that can be robbed.
        # TC: O(n)
        # - Initialize prev and prev2: O(1).
        # - Iterate over the remaining houses: O(n).
        # - Each DP state is calculated using constant-time operations: O(1).
        # - Overall time complexity: O(n).
        # SC: O(1)
        # - Only three variables are used: prev, prev2, and curr_idx.
        # - No additional DP array or data structure is required.
        # - Overall auxiliary space is O(1).
        # where n = len(nums).

        # get the maximum amount from the first house
        prev = nums[0]

        # initialize the maximum amount before the previous house
        prev2 = 0

        # iterate over the remaining houses starting from index 1
        for i in range(1, len(nums)):

            # initialize the amount obtained by robbing the current house
            pick = nums[i]

            # add the maximum amount from two houses before the current house
            if i > 1:
                pick += prev2

            # calculate the amount obtained by skipping the current house
            nonPick = prev

            # choose the maximum amount between picking and skipping the current house
            curr_idx = max(pick, nonPick)

            # update prev2 to store the previous DP state
            prev2 = prev

            # update prev to store the current DP state
            prev = curr_idx

        # return the maximum amount of money that can be robbed
        return prev
