# 2188. Minimum Time to Finish the Race  [Hard]
# Topics: Array, Dynamic Programming
# Runtime: 352 ms (beats 60.87%) | Memory: 48.4 MB (beats 50%)
# Submitted: 2026-12-31 18:02
# https://leetcode.com/problems/minimum-time-to-finish-the-race/

class Solution:
    def minimumFinishTime(self, tires: list[list[int]], changeTime: int, numLaps: int) -> int:

        # Approach: Dynamic Programming (DP) + Preprocessing
        # The goal is to find the minimum time required to complete all numLaps.
        # A tire's lap time increases exponentially:
        # - First lap takes f seconds.
        # - Each subsequent lap takes r times the previous lap time.
        # Since tire degradation increases lap times exponentially,
        # it eventually becomes cheaper to change to a fresh tire
        # rather than continue using the current tire.
        # Therefore, instead of considering every possible tire
        # for every lap, we first preprocess the minimum time needed
        # to complete j consecutive laps using a single tire.
        # Step 1: Preprocessing
        # - Create a best array where best[j] represents the minimum
        #   time required to complete j consecutive laps using one tire.
        # - Iterate through every available tire [f, r].
        # - Calculate the lap times for consecutive laps using that tire.
        # - Maintain a running total of the lap times.
        # - Update best[j] with the minimum running total across all tires.
        # - Stop considering a tire once its next lap takes longer than
        #   changing to a fresh tire and completing one lap.
        # Since 1 <= f, changeTime <= 10^5 and r >= 2,
        # at most 17 consecutive laps need to be considered.
        # Step 2: Dynamic Programming
        # - Define dp[i] as the minimum time required to complete exactly i laps.
        # - Initialize dp[0] = -changeTime to avoid charging for changing
        #   tires before the first lap.
        # - For every i from 1 to numLaps, consider all possible sizes
        #   of the final group of consecutive laps.
        # - Let j represent the number of laps in the final group.
        # - The first i-j laps have already been completed optimally,
        #   which costs dp[i-j].
        # - Changing to a fresh tire costs changeTime.
        # - Completing the final j consecutive laps costs best[j].
        # - Update dp[i] with the minimum total time across all choices of j.
        # DP recurrence:
        # dp[i] = min(
        #     dp[i],
        #     dp[i-j] + changeTime + best[j]
        # )
        # Finally, return dp[numLaps], which represents the minimum
        # time required to complete all laps.
        # TC: O(17 * n + 17 * numLaps)
        # - Initialize the best array: O(17).
        # - Preprocessing iterates through every tire and considers
        #   at most 17 consecutive laps: O(17 * n).
        # - Initialize the DP array: O(numLaps).
        # - DP considers at most 17 possible final group sizes
        #   for each of numLaps states: O(17 * numLaps).
        # - Overall time complexity: O(n + numLaps).
        # SC: O(numLaps + 18)
        # - Best array requires O(18) space.
        # - DP array requires O(numLaps + 1) space.
        # - No additional data structures are required.
        # - Overall space complexity: O(numLaps).
        # where n = len(tires) and numLaps is the total number of laps.

        # Step 1: Preprocessing

        # Create an array to store the minimum time required
        # to complete j consecutive laps using a single tire.
        # Indices 0 through 17 are needed.
        best = [float('inf')] * 18

        # Iterate over every available tire.
        for f, r in tires:

            # Initialize the current lap time to the first lap time.
            lap = f

            # Initialize the total time for consecutive laps.
            total = 0

            # Consider at most 17 consecutive laps using this tire.
            for j in range(1, 18):

                # If continuing with the current tire costs more
                # than changing to a fresh tire and completing one lap,
                # there is no benefit in extending this tire's run.
                if lap > f + changeTime:
                    break

                # Add the current lap time to the running total.
                total += lap

                # Update the minimum time required to complete
                # j consecutive laps using a single tire.
                best[j] = min(best[j], total)

                # Calculate the next lap time by applying
                # the tire's degradation multiplier.
                lap *= r

        # Step 2: Dynamic Programming

        # Create a DP array where dp[i] represents the minimum
        # time required to complete exactly i laps.
        dp = [float('inf')] * (numLaps + 1)

        # Initialize dp[0] to -changeTime to avoid charging
        # for changing tires before the first group of laps.
        dp[0] = -changeTime

        # Iterate over every possible number of completed laps.
        for i in range(1, numLaps + 1):

            # Consider all possible sizes of the final group
            # of consecutive laps, up to a maximum of 17.
            for j in range(1, min(i, 17) + 1):

                # Calculate the total time:
                # 1. dp[i-j]: Minimum time to complete the first i-j laps.
                # 2. changeTime: Time required to change to a fresh tire.
                # 3. best[j]: Minimum time to complete the final j laps
                #    using the same tire.
                # Update dp[i] with the minimum time across all choices.
                dp[i] = min(
                    dp[i],
                    dp[i - j] + best[j] + changeTime
                )

        # Return the minimum time required to complete all laps.
        return dp[numLaps]
