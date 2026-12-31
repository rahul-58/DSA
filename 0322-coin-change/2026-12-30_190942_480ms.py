# 322. Coin Change  [Medium]
# Topics: Array, Dynamic Programming, Breadth-First Search, Knapsack Problem, Complete Knapsack
# Runtime: 480 ms (beats 63.33%) | Memory: 19.7 MB (beats 33.06%)
# Submitted: 2026-12-30 19:09
# https://leetcode.com/problems/coin-change/

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        # 1st Approach: Use Dynamic Programming (Bottom-Up Tabulation) with
        # Unbounded Knapsack to find the minimum number of coins needed
        # to make the given amount.
        # Each coin can be used unlimited times, so we can reuse the same coin
        # when calculating the minimum number of coins for a particular amount.
        # Define dp[i] as the minimum number of coins required to make amount i.
        # Initialize the DP array with infinity because initially no amount
        # can be formed using the available coins.
        # Set dp[0] = 0 because zero coins are needed to make amount 0.
        # Iterate over each coin and consider all amounts starting from
        # the current coin value up to the target amount.
        # For every amount i, we have two choices:
        # 1. Skip the current coin and keep the existing value dp[i].
        # 2. Pick the current coin and add 1 to dp[i - coin].
        # Since coins can be reused unlimited times, iterate amounts from
        # left to right so the current coin can be used multiple times.
        # Choose the minimum of these two choices and update dp[i].
        # After processing all coins, dp[amount] contains the minimum number
        # of coins required to make the target amount.
        # If dp[amount] is still infinity, the amount cannot be formed,
        # so return -1.
        # TC: O(n * amount)
        # - Initialize the DP array: O(amount).
        # - Iterate over all n coins.
        # - For each coin, iterate through amounts from coin to amount: O(amount).
        # - Each DP state is updated in O(1) time.
        # - Overall time complexity: O(n * amount).
        # SC: O(amount)
        # - DP array requires O(amount) space.
        # - No additional data structures are used.
        # - Overall auxiliary space is O(amount).
        # where n = len(coins) and amount = target amount.

        # initialize the DP array with infinity to represent unreachable amounts
        dp = [float('inf')] * (amount + 1)

        # initialize the base case because zero coins are needed to make amount 0
        dp[0] = 0

        # iterate over all available coin denominations
        for coin in coins:

            # iterate over all amounts that can be formed using the current coin
            for i in range(coin, amount + 1):

                # choose the minimum between skipping or picking the current coin
                dp[i] = min(dp[i], dp[i - coin] + 1)

        # check if the target amount can be formed using the available coins
        if dp[amount] == float('inf'):

            # return -1 if the target amount cannot be formed
            return -1

        # return the minimum number of coins required to make the target amount
        return dp[amount]

        # Ex: coins = [1,2,5], amount = 11
        # dp = [0, inf, inf, inf, inf, inf, inf, inf, inf, inf, inf, inf]
        # Iterating Through Coins:

        # Coin = 1:

        # For i = 1: dp[1] = min(dp[1], dp[0] + 1) = min(inf, 0 + 1) = 1
        # For i = 2: dp[2] = min(dp[2], dp[1] + 1) = min(inf, 1 + 1) = 2
        # For i = 3: dp[3] = min(dp[3], dp[2] + 1) = min(inf, 2 + 1) = 3
        # Continue updating dp for all amounts up to 11.
        # dp = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

        # Coin = 2:

        # For i = 2: dp[2] = min(dp[2], dp[0] + 1) = min(2, 0 + 1) = 1
        # For i = 3: dp[3] = min(dp[3], dp[1] + 1) = min(3, 1 + 1) = 2
        # For i = 4: dp[4] = min(dp[4], dp[2] + 1) = min(4, 1 + 1) = 2
        # Continue updating dp for all amounts up to 11.
        # dp = [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6]

        # Coin = 5:

        # For i = 5: dp[5] = min(dp[5], dp[0] + 1) = min(3, 0 + 1) = 1
        # For i = 6: dp[6] = min(dp[6], dp[1] + 1) = min(3, 1 + 1) = 2
        # For i = 7: dp[7] = min(dp[7], dp[2] + 1) = min(4, 1 + 1) = 2
        # Continue updating dp for all amounts up to 11.
        # dp = [0, 1, 1, 2, 2, 1, 2, 2, 3, 3, 4, 3]
