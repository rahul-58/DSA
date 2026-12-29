# 49. Group Anagrams  [Medium]
# Topics: Array, Hash Table, String, Sorting
# Runtime: 18 ms (beats 26.74%) | Memory: 24 MB (beats 13.19%)
# Solved in 5 min
# Submitted: 2026-12-28 16:31
# https://leetcode.com/problems/group-anagrams/

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        # # 1st Approach: Use defaultdict(list) and store the sorted version
        # # of each string as the key and append the original words into the dict.
        # # Anagrams contain the exact same characters, but their character
        # # ordering can be different.
        # # By sorting each word, all anagrams will produce the same sorted string.
        # # Use defaultdict(list) to automatically create an empty list whenever
        # # a new sorted string key is encountered.
        # # Iterate over every word in strs:
        # # 1. Sort the characters of the current word.
        # # 2. Join the sorted characters to create a string key.
        # # 3. Append the original word to the list corresponding to that key.
        # # Finally, return all the grouped anagrams using anagrams.values().
        # # TC: O(n * k log k)
        # # - n represents the number of strings.
        # # - k represents the maximum length of a string.
        # # - Sorting each string takes O(k log k).
        # # - Processing all n strings takes O(n * k log k).
        # # SC: O(n * k)
        # # - Dictionary stores all n original strings.
        # # - Sorted keys require additional space.
        # # - Overall space complexity: O(n * k).

        # # create a defaultdict where each key maps to a list
        # anagrams = defaultdict(list)

        # # iterate over every word in strs
        # for word in strs:

        #     # sort the characters of the current word and join them
        #     # to create a common key for all anagrams
        #     sorted_word = ''.join(sorted(word))

        #     # append the original word to the corresponding anagram group
        #     anagrams[sorted_word].append(word)

        # # return all grouped anagrams
        # return list(anagrams.values())


        # 2nd Approach: Use Hash Map + Character Frequency Count.
        # Anagrams contain exactly the same characters with the same frequencies.
        # Instead of sorting every word, calculate the frequency of each character.
        # Since the problem contains lowercase English letters, create an array
        # of size 26 to store the frequency of every character.
        # Use the frequency array converted into a tuple as the dictionary key.
        # All anagrams will have the same character frequency tuple.
        # Iterate over every word in strs:
        # 1. Initialize a frequency array of size 26 with zeros.
        # 2. Iterate over every character in the current word.
        # 3. Calculate its position using ord(char) - ord('a').
        # 4. Increment the frequency at that position.
        # 5. Convert the frequency array into a tuple because lists cannot
        #    be used as dictionary keys.
        # 6. Append the original word to the corresponding dictionary key.
        # Finally, return all grouped anagrams using anagrams.values().
        # TC: O(n * k)
        # - n represents the number of strings.
        # - k represents the maximum length of a string.
        # - Creating the frequency array takes O(26), which is O(1).
        # - Iterating over each word takes O(k).
        # - Overall time complexity: O(n * k).
        # SC: O(n * k)
        # - Dictionary stores all n original strings.
        # - Each unique frequency tuple requires O(26) = O(1) space.
        # - Overall space complexity: O(n * k).

        # create a defaultdict where each key maps to a list
        anagrams = defaultdict(list)

        # iterate over every word in strs
        for word in strs:

            # create a frequency array of size 26
            freq = [0] * 26

            # iterate over every character in the current word
            for char in word:

                # calculate the character's index and increment its frequency
                idx = ord(char) - ord('a')
                freq[idx] += 1

            # convert the frequency array into a tuple to use it as a dictionary key
            key = tuple(freq)

            # append the original word to the corresponding anagram group
            anagrams[key].append(word)

        # return all grouped anagrams
        return list(anagrams.values())
