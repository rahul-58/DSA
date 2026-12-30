# 2053. Kth Distinct String in an Array  [Easy]
# Topics: Array, Hash Table, String, Counting
# Runtime: 0 ms (beats 100%) | Memory: 19.4 MB (beats 41.13%)
# Solved in 3 min
# Daily Challenge (2026-12-30)
# Submitted: 2026-12-29 17:31
# https://leetcode.com/problems/kth-distinct-string-in-an-array/

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        # 1st Approach: Use a Hash Map (Counter) to find the kth distinct string.
        # Count the frequency of every string in the array.
        # Traverse the frequency map in insertion order.
        # For every string:
        # - Check if its frequency is exactly 1.
        # - If yes, decrement k.
        # - If k becomes 0, return the current string.
        # If no kth distinct string is found, return an empty string.
        # TC: O(n)
        # - Building the frequency map takes O(n).
        # - Traversing the frequency map takes O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Frequency map stores at most n distinct strings.
        # where n = total number of strings in the array.

        # initialize a counter to store the frequency of each string
        c = Counter(arr)

        # traverse the frequency map in insertion order
        for key, val in c.items():

            # check if the current string is distinct
            if val == 1:

                # decrement k for every distinct string found
                k -= 1

                # return the current string if it is the kth distinct string
                if k == 0:
                    return key

        # return an empty string if fewer than k distinct strings exist
        return ""
