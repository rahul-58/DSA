# 139. Word Break  [Medium]
# Topics: Array, Hash Table, String, Dynamic Programming, Trie, Memoization, Brute-Force Search
# Runtime: 4 ms (beats 47.86%) | Memory: 19.3 MB (beats 25.8%)
# Solved in 38 min
# Submitted: 2026-12-23 12:24
# https://leetcode.com/problems/word-break/

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        
        # Approach: Use Dynamic Programming to determine whether the string can be
        # segmented into words that exist in wordDict.
        # Convert wordDict into a set for O(1) average-time lookups.
        # Use a DP array where dp[i] represents whether the first i characters of
        # the string can be segmented into valid dictionary words.
        # For each position i, check all possible split positions j.
        # If dp[j] is True and s[j:i] exists in the dictionary, mark dp[i] as True.
        # Important: Both conditions must be satisfied. The substring before j
        # must be segmentable, and the substring from j to i must be a valid word.
        # TC: O(n^3) - Outer loop runs n times, inner loop runs up to n times,
        # and creating/hashing each substring s[j:i] takes O(n) time in the worst case.
        # SC: O(n + total dictionary characters) - DP array takes O(n) space,
        # and the set stores all characters from wordDict.

        # Convert wordDict into a set for faster lookups
        words = set(wordDict)

        n = len(s)

        # Initialize DP array with False
        dp = [False] * (n + 1)

        # Base case: empty string can always be segmented
        dp[0] = True

        # Iterate over the string to check all possible prefixes
        for i in range(1, n + 1):

            # Check all possible split positions
            for j in range(i):

                # Check if the previous substring is valid and the current word exists
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break

        # Return whether the entire string can be segmented
        return dp[n]
