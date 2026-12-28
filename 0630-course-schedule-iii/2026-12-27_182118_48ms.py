# 630. Course Schedule III  [Hard]
# Topics: Array, Greedy, Sorting, Heap (Priority Queue)
# Runtime: 48 ms (beats 63.5%) | Memory: 23.2 MB (beats 73.49%)
# Solved in 9 min
# Submitted: 2026-12-27 18:21
# https://leetcode.com/problems/course-schedule-iii/

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        
        # Approach: Sort the courses by their lastDay in ascending order.
        # Use a max heap to keep track of the durations of selected courses.
        # Iterate over the sorted courses and add each course's duration to the heap.
        # Keep track of the total duration of all selected courses.
        # If the total duration exceeds the current course's deadline, remove the
        # course with the longest duration from the heap.
        # Important: We remove the longest course instead of necessarily removing
        # the current course because removing the longest duration frees up the
        # most time while sacrificing only one course.
        # Since courses are sorted by deadline, removing a course only decreases
        # the total duration, so all previously satisfied deadlines remain valid.
        # TC: O(n log n), SC: O(n)

        # Sort courses by their lastDay in ascending order
        courses.sort(key=lambda x: x[1])

        max_heap = []
        total_days = 0

        # Iterate over courses sorted by their deadlines
        for duration, last_day in courses:

            # Add the current course duration to the total
            total_days += duration

            # Push negative duration to simulate a max heap
            heapq.heappush(max_heap, -duration)

            # If total duration exceeds the current deadline,
            # remove the course with the longest duration
            if total_days > last_day:

                # Remove the longest course from the heap
                longest = -heapq.heappop(max_heap)

                # Update total duration after removing the course
                total_days -= longest

        # Return the maximum number of courses that can be taken
        return len(max_heap)
