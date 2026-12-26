# 887. Super Egg Drop  [Hard]
# Topics: Math, Binary Search, Dynamic Programming
# Runtime: 949 ms (beats 15.04%) | Memory: 67.1 MB (beats 5.01%)
# Solved in 66 min
# Submitted: 2026-12-25 19:16
# https://leetcode.com/problems/super-egg-drop/

class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        
        # Approach: Use top-down DP with memoization and binary search to find
        # the minimum number of drops needed to determine the critical floor
        # in the worst case.
        # Define dp(k, n) as the minimum number of drops needed with k eggs
        # and n floors.
        # For each possible dropping floor (mid), consider two scenarios:
        # 1. Egg breaks:
        #    We have k - 1 eggs remaining and need to investigate mid - 1 floors.
        #    breaks = dp(k - 1, mid - 1)
        # 2. Egg survives:
        #    We still have k eggs and need to investigate n - mid floors.
        #    survives = dp(k, n - mid)
        # Since we don't know which scenario will happen, we take the maximum
        # of both scenarios to account for the worst case.
        # Add 1 for the current egg drop.
        # Use binary search on the dropping floor (mid) because:
        # 1. As mid increases, breaks increases because there are more floors
        #    below mid to investigate.
        # 2. As mid increases, survives decreases because there are fewer floors
        #    above mid to investigate.
        # Find the optimal dropping floor that balances both scenarios:
        # 1. If breaks > survives, move left to reduce the more expensive break case.
        # 2. If survives >= breaks, move right to reduce the more expensive survive case.
        # Important: We use max to account for the worst-case scenario and min
        # to find the dropping floor that minimizes the worst-case number of drops.
        # TC: O(k * n * log n)
        # DP states: O(k * n), since k ranges from 1 to k and n ranges from 0 to n.
        # Binary search: O(log n) per DP state to find the optimal dropping floor.
        # SC: O(k * n)
        # Memoization cache: O(k * n) to store the result of each DP state.
        # Recursion stack: O(k + n) maximum depth.

        @cache
        def dp(k, n):

            # Base case: No floors or one floor
            # 0 floors require 0 drops, 1 floor requires 1 drop.
            if n == 0 or n == 1:
                return n

            # Base case: With one egg, we must test floors sequentially
            # because breaking the egg would prevent us from testing lower floors.
            if k == 1:
                return n

            left, right = 1, n

            res = float('inf')

            # Binary search for the optimal dropping floor
            while left <= right:

                mid = (left + right) // 2

                # Case 1: Egg breaks
                # We lose one egg and only need to investigate floors below mid.
                breaks = dp(k - 1, mid - 1)

                # Case 2: Egg survives
                # We keep the same number of eggs and investigate floors above mid.
                survives = dp(k, n - mid)

                # Calculate the worst-case number of drops
                # Add 1 for the current drop from floor mid.
                worst = 1 + max(breaks, survives)

                # Update the minimum worst-case number of drops
                # across all dropping floors considered.
                res = min(res, worst)

                # If breaks > survives, the break scenario is more expensive.
                # Try a lower floor to reduce the number of floors below mid.
                if breaks > survives:
                    right = mid - 1

                # If survives >= breaks, the survive scenario is more expensive
                # or equal. Try a higher floor to reduce the floors above mid.
                else:
                    left = mid + 1

            # Return the minimum worst-case number of drops
            return res

        return dp(k, n)
