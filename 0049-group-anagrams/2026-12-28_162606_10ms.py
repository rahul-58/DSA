# 49. Group Anagrams  [Medium]
# Topics: Array, Hash Table, String, Sorting
# Runtime: 10 ms (beats 97%) | Memory: 22 MB (beats 55.61%)
# Solved in 2 min
# Submitted: 2026-12-28 16:26
# https://leetcode.com/problems/group-anagrams/

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        # Approach: Use defaultdict(list) and store the sorted version
        # of each string as the key and append the original words into the dict.
        # Anagrams contain the exact same characters, but their character
        # ordering can be different.
        # By sorting each word, all anagrams will produce the same sorted string.
        # Use defaultdict(list) to automatically create an empty list whenever
        # a new sorted string key is encountered.
        # Iterate over every word in strs:
        # 1. Sort the characters of the current word.
        # 2. Join the sorted characters to create a string key.
        # 3. Append the original word to the list corresponding to that key.
        # Finally, return all the grouped anagrams using anagrams.values().
        # TC: O(n * k log k)
        # - n represents the number of strings.
        # - k represents the maximum length of a string.
        # - Sorting each string takes O(k log k).
        # - Processing all n strings takes O(n * k log k).
        # SC: O(n * k)
        # - Dictionary stores all n original strings.
        # - Sorted keys require additional space.
        # - Overall space complexity: O(n * k).

        # create a defaultdict where each key maps to a list
        anagrams = defaultdict(list)

        # iterate over every word in strs
        for word in strs:

            # sort the characters of the current word and join them
            # to create a common key for all anagrams
            sorted_word = ''.join(sorted(word))

            # append the original word to the corresponding anagram group
            anagrams[sorted_word].append(word)

        # return all grouped anagrams
        return list(anagrams.values())
