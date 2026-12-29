# 347. Top K Frequent Elements  [Medium]
# Topics: Array, Hash Table, Divide and Conquer, Sorting, Heap (Priority Queue), Bucket Sort, Counting, Quickselect
# Runtime: 4 ms (beats 77.12%) | Memory: 22.7 MB (beats 71.56%)
# Solved in 3 min
# Submitted: 2026-12-28 21:37
# https://leetcode.com/problems/top-k-frequent-elements/

from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # # 1st Approach: Use a HashMap to calculate the frequency of each number
        # # and Sorting to retrieve the k most frequent elements.
        # # Initialize a dictionary to store each number and its frequency.
        # # Traverse the nums array and increment the frequency of every number.
        # # Sort the dictionary items based on their frequencies in descending order.
        # # Extract the first k elements from the sorted dictionary.
        # # Return the extracted elements as the result.
        # # TC: O(n log n)
        # # - Building the frequency dictionary takes O(n).
        # # - Sorting the dictionary entries takes O(m log m), where m is the
        # #   number of distinct elements.
        # # - Extracting the top k elements takes O(k).
        # # - Since m <= n, overall time complexity is O(n log n).
        # # SC: O(n)
        # # - Frequency dictionary requires O(m) space.
        # # - Sorted dictionary items require O(m) additional space.
        # # - Overall auxiliary space complexity is O(n).
        # # where n = len(nums) and m = number of distinct elements.

        # # get the length of the input array
        # n = len(nums)

        # # handle the edge case where k is greater than the number of elements
        # if k > n:
        #     return []

        # # create a dictionary to store numbers and their frequencies
        # d = defaultdict(int)

        # # traverse the nums array and calculate the frequency of each number
        # for i in nums:

        #     # increment the frequency of the current number
        #     d[i] += 1

        # # sort the dictionary items by frequency in descending order
        # sorted_freq = sorted(d.items(), key=lambda x: x[1], reverse=True)

        # # extract and return the first k numbers from the sorted items
        # return [item[0] for item in sorted_freq[:k]]


        # 2nd Approach: Use a HashMap to calculate the frequency of each number
        # and a Min Heap to maintain the k most frequent elements.
        # First, use Counter to calculate the frequency of each number.
        # Create an empty min heap to store (frequency, number) pairs.
        # Iterate over the frequency dictionary.
        # Push each (frequency, number) pair into the min heap.
        # If the heap size exceeds k, remove the element with the smallest frequency.
        # This ensures that the heap always contains at most k elements.
        # Since it is a min heap, the element with the smallest frequency
        # is always available at the root and can be removed in O(log k) time.
        # After processing all distinct numbers, the heap contains the k
        # most frequent elements.
        # Extract the numbers from the heap and return them.
        # TC: O(n + m log k)
        # - Building the frequency dictionary using Counter takes O(n).
        # - Iterating over m distinct elements takes O(m).
        # - Each heap insertion takes O(log k) time because the heap size
        #   is maintained at most k after each iteration.
        # - Each heap removal takes O(log k) time.
        # - Overall time complexity: O(n + m log k).
        # SC: O(m + k)
        # - Frequency dictionary requires O(m) space.
        # - Min heap stores at most k elements: O(k).
        # - Overall auxiliary space complexity: O(m + k).
        # where n = len(nums), m = number of distinct elements, and k = number of
        # most frequent elements to return.

        # calculate the frequency of each number using Counter
        freq = Counter(nums)

        # create an empty min heap to store (frequency, number) pairs
        heap = []

        # iterate over the frequency dictionary
        for num, count in freq.items():

            # push the (frequency, number) pair into the min heap
            heapq.heappush(heap, (count, num))

            # check if the heap size exceeds k
            if len(heap) > k:

                # remove the element with the smallest frequency
                heapq.heappop(heap)

        # extract the numbers from the heap and return them
        return [item[1] for item in heap]
