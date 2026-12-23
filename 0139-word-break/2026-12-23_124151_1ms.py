# 139. Word Break  [Medium]
# Topics: Array, Hash Table, String, Dynamic Programming, Trie, Memoization, Brute-Force Search
# Runtime: 1 ms (beats 85.63%) | Memory: 19.4 MB (beats 25.8%)
# Solved in 17 min
# Submitted: 2026-12-23 12:41
# https://leetcode.com/problems/word-break/

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        
        # # 1st Approach: Use Dynamic Programming to determine whether the string can be
        # # segmented into words that exist in wordDict.
        # # Convert wordDict into a set for O(1) average-time lookups.
        # # Use a DP array where dp[i] represents whether the first i characters of
        # # the string can be segmented into valid dictionary words.
        # # For each position i, check all possible split positions j.
        # # If dp[j] is True and s[j:i] exists in the dictionary, mark dp[i] as True.
        # # Important: Both conditions must be satisfied. The substring before j
        # # must be segmentable, and the substring from j to i must be a valid word.
        # # TC: O(n^3) - Outer loop runs n times, inner loop runs up to n times,
        # # and creating/hashing each substring s[j:i] takes O(n) time in the worst case.
        # # SC: O(n + total dictionary characters) - DP array takes O(n) space,
        # # and the set stores all characters from wordDict.

        # # Convert wordDict into a set for faster lookups
        # words = set(wordDict)

        # n = len(s)

        # # Initialize DP array with False
        # dp = [False] * (n + 1)

        # # Base case: empty string can always be segmented
        # dp[0] = True

        # # Iterate over the string to check all possible prefixes
        # for i in range(1, n + 1):

        #     # Check all possible split positions
        #     for j in range(i):

        #         # Check if the previous substring is valid and the current word exists
        #         if dp[j] and s[j:i] in words:
        #             dp[i] = True
        #             break

        # # Return whether the entire string can be segmented
        # return dp[n]


        # 2nd Approach: Same as above but with a little optimization
        # Use Dynamic Programming to determine whether the string can be
        # segmented into words that exist in wordDict.
        # Convert wordDict into a set for O(1) average-time lookups.
        # Use a DP array where dp[i] represents whether the first i characters of
        # the string can be segmented into valid dictionary words.
        # Find the maximum word length in wordDict to limit the substring checks.
        # For each position i, check only the previous L characters, where L is
        # the maximum word length in wordDict.
        # If dp[j] is True and s[j:i] exists in the dictionary, mark dp[i] as True.
        # Important: There is no need to check substrings longer than the maximum
        # dictionary word length because they cannot exist in wordDict.
        # TC: O(n * L^2) - Outer loop runs n times, inner loop checks at most L
        # positions, and substring creation/hashing takes up to O(L) time.
        # SC: O(n + total dictionary characters) - DP array takes O(n) space,
        # and the set stores all characters from wordDict.

        # Convert wordDict into a set for faster lookups
        words = set(wordDict)

        n = len(s)

        # Find the maximum word length in the dictionary
        max_len = 0

        for word in words:
            max_len = max(max_len, len(word))

        # Initialize DP array with False
        dp = [False] * (n + 1)

        # Base case: empty string can always be segmented
        dp[0] = True

        # Iterate over the string to check all possible prefixes
        for i in range(1, n + 1):

            # Check only the previous max_len characters
            for j in range(max(0, i - max_len), i):

                # Check if the previous substring is valid and the current word exists
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break

        # Return whether the entire string can be segmented
        return dp[n]
