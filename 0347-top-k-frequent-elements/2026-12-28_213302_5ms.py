# 347. Top K Frequent Elements  [Medium]
# Topics: Array, Hash Table, Divide and Conquer, Sorting, Heap (Priority Queue), Bucket Sort, Counting, Quickselect
# Runtime: 5 ms (beats 57.95%) | Memory: 22.7 MB (beats 86.86%)
# Solved in 2 min
# Submitted: 2026-12-28 21:33
# https://leetcode.com/problems/top-k-frequent-elements/

from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # 1st Approach: Use a HashMap to calculate the frequency of each number
        # and Sorting to retrieve the k most frequent elements.
        # Initialize a dictionary to store each number and its frequency.
        # Traverse the nums array and increment the frequency of every number.
        # Sort the dictionary items based on their frequencies in descending order.
        # Extract the first k elements from the sorted dictionary.
        # Return the extracted elements as the result.
        # TC: O(n log n)
        # - Building the frequency dictionary takes O(n).
        # - Sorting the dictionary entries takes O(m log m), where m is the
        #   number of distinct elements.
        # - Extracting the top k elements takes O(k).
        # - Since m <= n, overall time complexity is O(n log n).
        # SC: O(n)
        # - Frequency dictionary requires O(m) space.
        # - Sorted dictionary items require O(m) additional space.
        # - Overall auxiliary space complexity is O(n).
        # where n = len(nums) and m = number of distinct elements.

        # get the length of the input array
        n = len(nums)

        # handle the edge case where k is greater than the number of elements
        if k > n:
            return []

        # create a dictionary to store numbers and their frequencies
        d = defaultdict(int)

        # traverse the nums array and calculate the frequency of each number
        for i in nums:

            # increment the frequency of the current number
            d[i] += 1

        # sort the dictionary items by frequency in descending order
        sorted_freq = sorted(d.items(), key=lambda x: x[1], reverse=True)

        # extract and return the first k numbers from the sorted items
        return [item[0] for item in sorted_freq[:k]]
