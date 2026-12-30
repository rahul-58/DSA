# 315. Count of Smaller Numbers After Self  [Hard]
# Topics: Array, Binary Search, Divide and Conquer, Binary Indexed Tree, Segment Tree, Merge Sort, Ordered Set, Treap
# Runtime: 997 ms (beats 60.33%) | Memory: 80 MB (beats 13.96%)
# Solved in 205 min
# Submitted: 2026-12-29 21:46
# https://leetcode.com/problems/count-of-smaller-numbers-after-self/

from sortedcontainers import SortedList

class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:

        # # 1st Approach: Use a SortedList and Binary Search.
        # # Traverse the array from right to left.
        # # Maintain a SortedList containing elements to the right of the current index.
        # # For every element:
        # # - Use bisect_left() to find the insertion position of the current element.
        # # - This position represents the number of elements smaller than the current element.
        # # - Append the position to the result.
        # # - Insert the current element into the SortedList.
        # # Finally, reverse the result to restore the original array order.
        # # TC: O(n log n)
        # # - Traverse all n elements: O(n).
        # # - bisect_left() takes O(log n) per element.
        # # - add() takes O(log n) approximately with SortedList.
        # # - Overall time complexity: O(n log n) approximately.
        # # SC: O(n)
        # # - SortedList stores at most n elements: O(n).
        # # - Result array stores n elements: O(n).
        # # where n = length of nums.

        # # initialize a SortedList to maintain elements to the right
        # sorted_list = SortedList()

        # # initialize the result array
        # res = []

        # # traverse the array from right to left
        # for i in range(len(nums) - 1, -1, -1):

        #     # find the insertion position of the current element
        #     # this gives the number of elements smaller than nums[i]
        #     idx = sorted_list.bisect_left(nums[i])

        #     # append the count of smaller elements to the result
        #     res.append(idx)

        #     # insert the current element into the SortedList
        #     sorted_list.add(nums[i])

        # # reverse the result to restore the original array order
        # return res[::-1]


        # 2nd Approach: Using Merge Sort (Descending Order) - Divide and Conquer.
        # Use Merge Sort to count the number of smaller elements
        # appearing to the right of each element.
        # Instead of sorting the actual numbers, maintain an indices array
        # that stores the original indices of the elements.
        # This allows us to update the result at the correct original positions.
        # Divide the indices array into two halves recursively.
        # Sort both halves in descending order based on their corresponding values.
        # During the merge step:
        # - Compare the current elements from the left and right halves.
        # - If the left element is greater than the right element:
        #   - Add the left element to the temporary array.
        #   - All remaining elements in the right half are smaller
        #     than the current left element because the right half
        #     is sorted in descending order.
        #   - Add the number of remaining right-half elements
        #     (right - j + 1) to the result of the current left element.
        # - Otherwise:
        #   - Add the right element to the temporary array.
        #   - Move the right pointer forward.
        # - Continue until both halves are completely merged.
        # TC: O(n log n)
        # - Merge Sort divides the array into log n levels.
        # - At each level, merging all elements takes O(n) time.
        # - Overall time complexity: O(n log n).
        # SC: O(n)
        # - Indices array stores n original indices: O(n).
        # - Temporary array used during merging: O(n).
        # - Result array stores n counts: O(n).
        # - Recursion stack takes O(log n) space.
        # - Overall auxiliary space complexity: O(n).
        # where n = length of nums.

        # initialize the result array with zeros
        res = [0] * len(nums)

        # initialize an indices array containing the original indices
        # instead of sorting the actual numbers, sort their indices
        indices = list(range(len(nums)))

        def merge_sort(left, right):

            # check if the current subarray contains zero or one element
            # a single element is already sorted
            if left >= right:
                return

            # calculate the middle index to divide the subarray into two halves
            mid = (left + right) // 2

            # recursively sort the left half in descending order
            merge_sort(left, mid)

            # recursively sort the right half in descending order
            merge_sort(mid + 1, right)

            # merge the two sorted halves and count smaller elements
            merge(left, mid, right)

        def merge(left, mid, right):

            # initialize a temporary array to store the merged indices
            temp = []

            # initialize pointers for the left and right halves
            i = left
            j = mid + 1

            # compare elements from both sorted halves
            while i <= mid and j <= right:

                # check if the current left element is greater
                # than the current right element
                if nums[indices[i]] > nums[indices[j]]:

                    # add the left element to the temporary array
                    temp.append(indices[i])

                    # all remaining elements in the right half are smaller
                    # because the right half is sorted in descending order
                    # count all remaining right-half elements
                    res[indices[i]] += (right - j + 1)

                    # move the left pointer forward
                    i += 1

                else:

                    # add the right element to the temporary array
                    temp.append(indices[j])

                    # move the right pointer forward
                    j += 1

            # process the remaining elements in the left half
            while i <= mid:

                # add the remaining left element to the temporary array
                temp.append(indices[i])

                # move the left pointer forward
                i += 1

            # process the remaining elements in the right half
            while j <= right:

                # add the remaining right element to the temporary array
                temp.append(indices[j])

                # move the right pointer forward
                j += 1

            # copy the merged indices back into the original indices array
            indices[left:right + 1] = temp

        # start Merge Sort on the entire indices array
        merge_sort(0, len(nums) - 1)

        # return the counts in the original array order
        return res
