# 319. Bulb Switcher  [Medium]
# Topics: Math, Brainteaser
# Runtime: 0 ms (beats 100%) | Memory: 19 MB (beats 81.18%)
# Solved in 20 min
# Submitted: 2026-12-24 17:04
# https://leetcode.com/problems/bulb-switcher/

class Solution:
    def bulbSwitch(self, n: int) -> int:

        # Approach: A bulb at position i is toggled once for every
        # divisor of i.
        # Divisors normally occur in pairs, resulting in an even
        # number of toggles, so the bulb ends up OFF.
        # Perfect squares have an odd number of divisors because
        # their square root pairs with itself.
        # Therefore, only bulbs at perfect-square positions remain ON.
        # Count the perfect squares <= n.
        # TC: O(1), SC: O(1)

        return int(n ** 0.5)
