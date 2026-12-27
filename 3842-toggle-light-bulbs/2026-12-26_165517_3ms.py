# 3842. Toggle Light Bulbs  [Easy]
# Topics: Array, Hash Table, Sorting, Simulation
# Runtime: 3 ms (beats 76.85%) | Memory: 19.4 MB (beats 10.56%)
# Solved in 4 min
# Submitted: 2026-12-26 16:55
# https://leetcode.com/problems/toggle-light-bulbs/

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        # Approach: Use Counter to count the frequency of each bulb.
        # Since each occurrence toggles the bulb, a bulb will be ON if
        # it is toggled an odd number of times and OFF if toggled an even
        # number of times.
        # Iterate over the Counter and append bulbs with odd frequencies
        # to the result array.
        # Finally, sort the result array in ascending order.
        # TC: O(n + u log u)
        # - Building the Counter takes O(n) time.
        # - Iterating over the unique bulbs takes O(u) time.
        # - Sorting the result takes O(u log u) time.
        # SC: O(u)
        # - The Counter requires O(u) space for unique bulbs.
        # - The result array requires O(u) space.

        # Count the frequency of each bulb
        c = Counter(bulbs)

        res = []

        # Iterate over the Counter
        for key, val in c.items():

            # If the frequency is odd, the bulb is ON
            if val % 2 == 1:
                res.append(key)

        # Return the bulbs in sorted order
        return sorted(res)
