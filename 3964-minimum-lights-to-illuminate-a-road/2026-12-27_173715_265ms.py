# 3964. Minimum Lights to Illuminate a Road  [Medium]
# Topics: Array, Prefix Sum
# Runtime: 265 ms (beats 58.03%) | Memory: 31.1 MB (beats 84.82%)
# Solved in 17 min
# Daily Challenge (2026-12-28)
# Submitted: 2026-12-27 17:37
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

class Solution:
    def minLights(self, lights: List[int]) -> int:

        # Approach: Use a Difference Array + Prefix Sum + Greedy.
        # First, use a difference array to track the illumination range of
        # every existing working bulb.
        # Each working bulb at index i with radius v illuminates the range
        # [max(0, i - v), min(n - 1, i + v)].
        # Calculate the prefix sum to determine which positions are already illuminated.
        # Then, identify consecutive segments of unilluminated positions.
        # Each additional bulb illuminates at most 3 consecutive positions.
        # Therefore, for every consecutive dark segment of length k, we need
        # ceil(k / 3) additional bulbs.
        # Sum the bulbs required for all dark segments to get the minimum answer.
        # TC: O(n)
        # - Build the difference array by iterating over all existing bulbs: O(n).
        # - Calculate prefix sums and identify dark segments: O(n).
        # - Each dark segment is processed in constant time.
        # SC: O(n)
        # - Difference array requires O(n) space.

        n = len(lights)

        # initialize the difference array
        diff = [0] * (n + 1)

        # iterate over existing working bulbs
        for i, v in enumerate(lights):

            # skip positions without a working bulb
            if v == 0:
                continue

            # calculate the left and right boundaries of the illumination range
            l = max(0, i - v)
            r = min(n - 1, i + v)

            # mark the beginning and end of the illumination range
            diff[l] += 1
            diff[r + 1] -= 1

        # add a sentinel to process any remaining dark segment
        diff[n] += 1

        # current illumination count
        curr = 0

        # length of the consecutive unilluminated segment
        cnt = 0

        # minimum number of additional bulbs required
        ans = 0

        # calculate prefix sum and identify dark segments
        for i in range(n + 1):

            # update the current illumination count
            curr += diff[i]

            # check if the current position is illuminated
            if curr > 0:

                # calculate additional bulbs needed for the previous dark segment
                ans += (cnt + 2) // 3

                # reset the dark segment length
                cnt = 0

            else:

                # increment the length of the dark segment
                cnt += 1

        # return the minimum number of additional bulbs required
        return ans
