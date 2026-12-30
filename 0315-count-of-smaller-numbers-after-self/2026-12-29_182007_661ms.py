# 315. Count of Smaller Numbers After Self  [Hard]
# Topics: Array, Binary Search, Divide and Conquer, Binary Indexed Tree, Segment Tree, Merge Sort, Ordered Set, Treap
# Runtime: 661 ms (beats 75.57%) | Memory: 37.6 MB (beats 62.34%)
# Submitted: 2026-12-29 18:20
# https://leetcode.com/problems/count-of-smaller-numbers-after-self/

from sortedcontainers import SortedList

class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:

        # 1st Approach: Use a SortedList and Binary Search.
        # Traverse the array from right to left.
        # Maintain a SortedList containing elements to the right of the current index.
        # For every element:
        # - Use bisect_left() to find the insertion position of the current element.
        # - This position represents the number of elements smaller than the current element.
        # - Append the position to the result.
        # - Insert the current element into the SortedList.
        # Finally, reverse the result to restore the original array order.
        # TC: O(n log n)
        # - Traverse all n elements: O(n).
        # - bisect_left() takes O(log n) per element.
        # - add() takes O(log n) approximately with SortedList.
        # - Overall time complexity: O(n log n) approximately.
        # SC: O(n)
        # - SortedList stores at most n elements: O(n).
        # - Result array stores n elements: O(n).
        # where n = length of nums.

        # initialize a SortedList to maintain elements to the right
        sorted_list = SortedList()

        # initialize the result array
        res = []

        # traverse the array from right to left
        for i in range(len(nums) - 1, -1, -1):

            # find the insertion position of the current element
            # this gives the number of elements smaller than nums[i]
            idx = sorted_list.bisect_left(nums[i])

            # append the count of smaller elements to the result
            res.append(idx)

            # insert the current element into the SortedList
            sorted_list.add(nums[i])

        # reverse the result to restore the original array order
        return res[::-1]
