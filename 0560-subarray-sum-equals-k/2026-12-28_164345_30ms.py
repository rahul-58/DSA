# 560. Subarray Sum Equals K  [Medium]
# Topics: Array, Hash Table, Prefix Sum
# Runtime: 30 ms (beats 82.81%) | Memory: 21.6 MB (beats 91.05%)
# Solved in 10 min
# Submitted: 2026-12-28 16:43
# https://leetcode.com/problems/subarray-sum-equals-k/

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # 1st Approach: Brute Force - Check all possible subarrays
        # Consider every possible starting index and expand the subarray to the right
        # while maintaining the current sum.
        # If the current sum equals k, increment the result.
        # TC: O(n^2)
        # - Iterate over every possible starting index: O(n).
        # - For each starting index, iterate over the remaining elements: O(n).
        # - Overall time complexity: O(n^2).
        # SC: O(1)
        # - Only a constant amount of extra space is used.
        # - Overall auxiliary space is O(1).

        # res = 0

        # # iterate over every possible starting index
        # for i in range(len(nums)):

        #     # initialize the current sum for each starting index
        #     curr_sum = 0

        #     # expand the subarray from index i to the right
        #     for j in range(i, len(nums)):

        #         # add the current element to the running sum
        #         curr_sum += nums[j]

        #         # check if the current subarray has sum equal to k
        #         if curr_sum == k:
        #             res += 1

        # # return the total number of subarrays whose sum equals k
        # return res


        # 2nd Approach: Prefix Sum + HashMap
        # Use a prefix sum and a hashmap to efficiently count the number of
        # subarrays whose sum equals k.
        # Maintain the frequency of every prefix sum encountered so far.
        # For the current prefix sum, if (curr_sum - k) exists in the hashmap,
        # it means there are one or more previous prefix sums that form a
        # subarray with sum equal to k.
        # Add the frequency of (curr_sum - k) to the result.
        # Store the current prefix sum in the hashmap and update its frequency.
        # Initialize the hashmap with {0: 1} to handle subarrays starting at index 0.
        # TC: O(n)
        # - Initialize the hashmap and variables: O(1).
        # - Iterate over nums and calculate the prefix sum: O(n).
        # - Hashmap lookup and frequency update take O(1) average time per element.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - The hashmap can store up to O(n) distinct prefix sums.
        # - Overall auxiliary space is O(n).

        # prefix_sum -> number of times it has occurred
        prefix = {0: 1}

        # initialize the current prefix sum
        curr_sum = 0

        # initialize the count of subarrays whose sum equals k
        res = 0

        # iterate over nums to calculate the prefix sum
        for num in nums:

            # add the current element to the running prefix sum
            curr_sum += num

            # check if curr_sum - k exists in the hashmap
            # if it exists, add its frequency to the result
            if curr_sum - k in prefix:
                res += prefix[curr_sum - k]

            # store the current prefix sum in the hashmap
            # increment its frequency if it already exists
            if curr_sum in prefix:
                prefix[curr_sum] += 1
            else:
                prefix[curr_sum] = 1

        # return the total number of subarrays whose sum equals k
        return res
