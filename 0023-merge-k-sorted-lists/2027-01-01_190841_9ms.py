# 23. Merge k Sorted Lists  [Hard]
# Topics: Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort, Tournament Sort
# Runtime: 9 ms (beats 77.47%) | Memory: 23.5 MB (beats 8.07%)
# Solved in 3 min
# Submitted: 2027-01-01 19:08
# https://leetcode.com/problems/merge-k-sorted-lists/

import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        # # 1st Approach: Use a Min-Heap to merge K sorted linked lists.
        # # Traverse all K linked lists and insert the value of every node into the min-heap.
        # # Since a min-heap always maintains the smallest element at the top,
        # # we can extract all elements in ascending order to construct the merged linked list.
        # # Initialize a dummy node to simplify the construction of the merged linked list.
        # # Repeatedly extract the smallest value from the min-heap and create a new node
        # # with that value.
        # # Append the newly created node to the merged linked list and move the tail pointer.
        # # Continue until the min-heap becomes empty.
        # # Return the merged linked list starting from dummy.next.
        # # TC: O(N log N)
        # # - Initialize the min-heap: O(1).
        # # - Traverse all K linked lists and insert all N node values into the min-heap: O(N log N).
        # # - Extract all N values from the min-heap: O(N log N).
        # # - Create and append N nodes to the merged linked list: O(N).
        # # - Overall time complexity: O(N log N).
        # # SC: O(N)
        # # - Min-heap stores all N node values: O(N).
        # # - Result linked list requires O(N) output space.
        # # - Auxiliary space excluding the output linked list: O(N).
        # # where N = total number of nodes across all K linked lists
        # # and K = len(lists).

        # # create a min-heap
        # hp = []

        # # create a dummy node to construct the merged linked list
        # dummy = ListNode(0)

        # # initialize a pointer to the dummy node
        # temp = dummy

        # # iterate over all K linked lists
        # for i, ll in enumerate(lists):

        #     # initialize a pointer to traverse the current linked list
        #     curr = ll

        #     # traverse the current linked list
        #     while curr:

        #         # insert the current node's value into the min-heap
        #         heapq.heappush(hp, curr.val)

        #         # move to the next node
        #         curr = curr.next

        # # process the heap until it becomes empty
        # while hp:

        #     # extract the smallest value from the min-heap
        #     val = heapq.heappop(hp)

        #     # create a new node with the extracted value
        #     ptr = ListNode(val)

        #     # append the newly created node to the merged linked list
        #     temp.next = ptr

        #     # move the tail pointer to the newly appended node
        #     temp = ptr

        # # return the merged linked list
        # return dummy.next


        # 2nd Approach: Use a Min-Heap with at most K nodes to merge K sorted linked lists.
        # Instead of inserting all N node values into the heap as in the 1st approach,
        # insert only the head node of each non-empty linked list into the min-heap.
        # Since every linked list is already sorted, the head node represents the
        # smallest available node from that particular linked list.
        # Therefore, the smallest node among all K linked lists is always available
        # at the top of the min-heap.
        # Repeatedly extract the smallest node from the min-heap and append it directly
        # to the merged linked list.
        # After extracting a node, check whether it has a next node.
        # If a next node exists, insert it into the min-heap because it is the next
        # smallest available candidate from that particular linked list.
        # Continue until the min-heap becomes empty.
        # Return the merged linked list starting from dummy.next.
        # Improvement over the 1st approach:
        # - 1st approach inserts all N node values into the heap, whereas this approach
        #   maintains at most K nodes in the heap, one candidate from each linked list.
        # - Since heap operations now take O(log K) instead of O(log N), time complexity
        #   improves from O(N log N) to O(N log K).
        # - Since the heap stores at most K nodes instead of N values, auxiliary space
        #   improves from O(N) to O(K).
        # - Additionally, this approach reuses the existing linked-list nodes instead
        #   of creating N new nodes.
        # TC: O(N log K)
        # - Initialize the min-heap with at most K head nodes: O(K log K).
        # - Extract N nodes from the min-heap: O(N log K).
        # - Insert at most N next nodes into the min-heap: O(N log K).
        # - Append extracted nodes to the merged linked list: O(N).
        # - Overall time complexity: O(N log K).
        # SC: O(K)
        # - Min-heap stores at most K nodes: O(K).
        # - Dummy node and pointers require O(1) extra space.
        # - Existing linked-list nodes are reused, so no additional output nodes
        #   need to be created.
        # - Overall auxiliary space: O(K).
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

            # check if the current linked list is not empty
            if ll:

                # insert the head node's value, list index, and node into the min-heap
                heapq.heappush(hp, (ll.val, i, ll))

        # process the heap until it becomes empty
        while hp:

            # extract the smallest node's value, list index, and node from the min-heap
            val, i, curr = heapq.heappop(hp)

            # append the extracted node to the merged linked list
            temp.next = curr

            # move the tail pointer to the newly appended node
            temp = temp.next

            # check if the extracted node has a next node
            if curr.next:

                # insert the next node from the same linked list into the min-heap
                heapq.heappush(hp, (curr.next.val, i, curr.next))

        # terminate the merged linked list
        temp.next = None

        # return the merged linked list
        return dummy.next
