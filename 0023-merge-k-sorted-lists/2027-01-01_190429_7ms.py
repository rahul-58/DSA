# 23. Merge k Sorted Lists  [Hard]
# Topics: Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort, Tournament Sort
# Runtime: 7 ms (beats 95.21%) | Memory: 23.8 MB (beats 6.28%)
# Solved in 188 min
# Submitted: 2027-01-01 19:04
# https://leetcode.com/problems/merge-k-sorted-lists/

import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        # 1st Approach: Use a Min-Heap to merge K sorted linked lists.
        # Traverse all K linked lists and insert the value of every node into the min-heap.
        # Since a min-heap always maintains the smallest element at the top,
        # we can extract all elements in ascending order to construct the merged linked list.
        # Initialize a dummy node to simplify the construction of the merged linked list.
        # Repeatedly extract the smallest value from the min-heap and create a new node
        # with that value.
        # Append the newly created node to the merged linked list and move the tail pointer.
        # Continue until the min-heap becomes empty.
        # Return the merged linked list starting from dummy.next.
        # TC: O(N log N)
        # - Initialize the min-heap: O(1).
        # - Traverse all K linked lists and insert all N node values into the min-heap: O(N log N).
        # - Extract all N values from the min-heap: O(N log N).
        # - Create and append N nodes to the merged linked list: O(N).
        # - Overall time complexity: O(N log N).
        # SC: O(N)
        # - Min-heap stores all N node values: O(N).
        # - Result linked list requires O(N) output space.
        # - Auxiliary space excluding the output linked list: O(N).
        # where N = total number of nodes across all K linked lists
        # and K = len(lists).

        # create a min-heap
        hp = []

        # create a dummy node to construct the merged linked list
        dummy = ListNode(0)

        # initialize a pointer to the dummy node
        temp = dummy

        # iterate over all K linked lists
        for i, ll in enumerate(lists):

            # initialize a pointer to traverse the current linked list
            curr = ll

            # traverse the current linked list
            while curr:

                # insert the current node's value into the min-heap
                heapq.heappush(hp, curr.val)

                # move to the next node
                curr = curr.next

        # process the heap until it becomes empty
        while hp:

            # extract the smallest value from the min-heap
            val = heapq.heappop(hp)

            # create a new node with the extracted value
            ptr = ListNode(val)

            # append the newly created node to the merged linked list
            temp.next = ptr

            # move the tail pointer to the newly appended node
            temp = ptr

        # return the merged linked list
        return dummy.next
