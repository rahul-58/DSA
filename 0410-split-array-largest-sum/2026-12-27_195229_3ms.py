# 410. Split Array Largest Sum  [Hard]
# Topics: Array, Binary Search, Dynamic Programming, Greedy, Prefix Sum
# Runtime: 3 ms (beats 35.16%) | Memory: 19.3 MB (beats 43.6%)
# Solved in 16 min
# Submitted: 2026-12-27 19:52
# https://leetcode.com/problems/split-array-largest-sum/

class Solution:

    # helper function to calculate the number of partitions required
    # when the maximum allowed subarray sum is mx
    def countPartition(self, nums, mx, n):

        # initialize the number of partitions
        partitions = 1

        # initialize the current subarray sum
        sb = 0

        # iterate over all elements
        for i in range(n):

            # if adding the current element does not exceed the maximum allowed sum
            # then safely add the current element to the current subarray
            if sb + nums[i] <= mx:

                # add the current element to the current subarray sum
                sb += nums[i]

            # if adding the current element exceeds the maximum allowed sum
            # then start a new partition
            else:

                # increment the number of partitions
                partitions += 1

                # start the new partition with the current element
                sb = nums[i]

        # return the total number of partitions required
        return partitions

    def splitArray(self, nums: List[int], k: int) -> int:

        # Approach: Use Binary Search on Answer to minimize the
        # maximum subarray sum while splitting the array into k partitions.
        # The goal is to divide the array into k non-empty contiguous subarrays
        # such that the largest subarray sum is minimized.
        # The answer lies between max(nums) and sum(nums).
        # max(nums) is the minimum possible answer because every element must
        # belong to some partition.
        # sum(nums) is the maximum possible answer when the entire array
        # belongs to a single partition.
        # Apply binary search on this answer range.
        # For every mid value, calculate the minimum number of partitions
        # required such that no partition has a sum greater than mid.
        # If the required number of partitions is <= k, then mid is a valid answer.
        # Since we want to minimize the maximum subarray sum, eliminate the right half
        # and search for a smaller valid answer in the left half.
        # Otherwise, more than k partitions are required, so mid is too small.
        # Eliminate the left half and search for a larger answer in the right half.
        # The smallest valid answer is returned.
        # TC: O(n * log(sum(nums) - max(nums) + 1))
        # - Calculate the maximum element: O(n).
        # - Calculate the total sum: O(n).
        # - Binary search runs in O(log(sum(nums) - max(nums) + 1)).
        # - Each binary search iteration calculates the required partitions: O(n).
        # - Overall time complexity: O(n * log(sum(nums) - max(nums) + 1)).
        # SC: O(1)
        # - Only a constant amount of additional space is used.
        # - Overall auxiliary space is O(1).
        # where n = len(nums).

        # get the length of the array
        n = len(nums)

        # handle the edge case when k is greater than the number of elements
        if k > n:
            return -1

        # calculate the maximum element in the array
        ma = max(nums)

        # calculate the sum of all elements
        su = sum(nums)

        # initialize the binary search range
        # the answer lies between the maximum element and the total sum
        left, right = ma, su

        # perform binary search on the answer
        while left <= right:

            # calculate the middle value
            mid = (left + right) // 2

            # calculate the number of partitions required for the current mid
            s = self.countPartition(nums, mid, n)

            # if the required number of partitions is <= k,
            # then mid is a valid answer and we can search for a smaller answer
            if s <= k:

                # eliminate the right half
                right = mid - 1

            # if more than k partitions are required,
            # then mid is too small and we need a larger maximum allowed sum
            else:

                # eliminate the left half
                left = mid + 1

        # return the smallest valid maximum subarray sum
        return left
