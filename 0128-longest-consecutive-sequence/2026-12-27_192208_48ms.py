# 128. Longest Consecutive Sequence  [Medium]
# Topics: Array, Hash Table, Union-Find
# Runtime: 48 ms (beats 75.85%) | Memory: 36.6 MB (beats 28.52%)
# Solved in 5 min
# Submitted: 2026-12-27 19:22
# https://leetcode.com/problems/longest-consecutive-sequence/

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # # 1st Approach: Sort the array and iterate over it to find the longest
        # # consecutive sequence.
        # # After sorting, consecutive elements will appear next to each other.
        # # Maintain a counter to track the length of the current consecutive sequence
        # # and a variable to track the maximum consecutive sequence length.
        # # If the current element is a duplicate of the previous element, skip it
        # # because duplicates should not increase the sequence length.
        # # If the current element is exactly one greater than the previous element,
        # # increment the current sequence counter.
        # # Otherwise, reset the counter to 1 because a new sequence starts.
        # # Update the maximum sequence length at every iteration.
        # # Return the maximum consecutive sequence length.
        # # TC: O(n log n)
        # # - Sorting the array takes O(n log n).
        # # - Iterating over the sorted array takes O(n).
        # # - Updating the current and maximum sequence lengths takes O(1).
        # # - Overall time complexity: O(n log n).
        # # SC: O(n)
        # # - sorted(nums) creates a new sorted list requiring O(n) space.
        # # - The remaining variables require O(1) space.
        # # - Overall auxiliary space: O(n).

        # # sort the array
        # nums = sorted(nums)

        # n = len(nums)

        # # edge case: if the array is empty, return 0
        # if n == 0:
        #     return 0

        # # initialize the current consecutive sequence count
        # cnt = 1

        # # initialize the maximum consecutive sequence length
        # mx = 1

        # # iterate over the sorted array starting from the second element
        # for i in range(1, n):

        #     # skip duplicates because they should not increase the sequence length
        #     if nums[i] == nums[i - 1]:
        #         continue

        #     # if the current element is consecutive to the previous element
        #     if nums[i] == nums[i - 1] + 1:

        #         # increment the current consecutive sequence count
        #         cnt += 1

        #     # if the elements are neither duplicates nor consecutive
        #     else:

        #         # reset the count because a new sequence starts
        #         cnt = 1

        #     # update the maximum consecutive sequence length
        #     mx = max(mx, cnt)

        # # return the longest consecutive sequence length
        # return mx


        # 2nd Approach: Use HashSet to find the longest consecutive sequence
        # efficiently using O(1) average-time lookups.
        # Insert all numbers into a set to eliminate duplicates and allow
        # constant-time average lookups.
        # Iterate over the numbers in the set and only start counting a sequence
        # when the previous number (num - 1) does not exist in the set.
        # This ensures that we only start counting from the beginning of a
        # consecutive sequence and avoid processing the same sequence multiple times.
        # For each starting number, initialize the current number and sequence length.
        # Continue checking whether the next consecutive number (current_num + 1)
        # exists in the set. If it does, increment the current number and sequence length.
        # Update the maximum sequence length after counting each consecutive sequence.
        # Return the maximum length found.
        # TC: O(n)
        # - Insert all numbers into the hash set: O(n).
        # - Iterate over all unique numbers in the set: O(n).
        # - Each number is visited at most twice during sequence counting:
        #   once as a starting number and once while extending a sequence: O(n).
        # - Hash set lookups take O(1) average time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Hash set requires O(n) space to store all unique numbers.
        # - Only a constant amount of additional space is used for tracking
        #   the current number, current sequence length, and maximum length.
        # - Overall auxiliary space is O(n).
        # where n = len(nums).

        # create a hash set containing all numbers
        num_set = set(nums)

        # initialize the maximum consecutive sequence length
        max_length = 0

        # iterate over all unique numbers in the set
        for num in num_set:

            # start counting only if the previous number does not exist
            if num - 1 not in num_set:

                # initialize the current number
                current_num = num

                # initialize the length of the current consecutive sequence
                current_length = 1

                # continue counting while the next consecutive number exists
                while current_num + 1 in num_set:

                    # move to the next consecutive number
                    current_num += 1

                    # increment the current sequence length
                    current_length += 1

                # update the maximum consecutive sequence length
                max_length = max(max_length, current_length)

        # return the length of the longest consecutive sequence
        return max_length
