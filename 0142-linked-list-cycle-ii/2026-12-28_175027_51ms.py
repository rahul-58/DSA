# 142. Linked List Cycle II  [Medium]
# Topics: Hash Table, Linked List, Two Pointers, Floyd's Cycle Finding Algorithm
# Runtime: 51 ms (beats 85.27%) | Memory: 22.3 MB (beats 39.72%)
# Solved in 3 min
# Submitted: 2026-12-28 17:50
# https://leetcode.com/problems/linked-list-cycle-ii/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        # 1st Approach: Use Slow and Fast Pointers (Floyd's Cycle Detection Algorithm)
        # to detect a cycle and find the starting node of the cycle.
        # Initialize two pointers, slow and fast, at the head of the linked list.
        # Move the slow pointer one node at a time.
        # Move the fast pointer two nodes at a time.
        # If slow and fast meet, a cycle exists.
        # Once a cycle is detected, move the slow pointer back to the head.
        # Keep the fast pointer at the meeting point.
        # Move both pointers one node at a time.
        # The point where both pointers meet again is the starting node
        # of the cycle.
        # If fast or fast.next becomes None, no cycle exists.
        # In that case, return None.
        # TC: O(n)
        # - Detecting the cycle takes O(n) time.
        # - Finding the starting node of the cycle takes O(n) time.
        # - Overall time complexity: O(n).
        # SC: O(1)
        # - Only two pointers are used: slow and fast.
        # - No additional data structures are required.
        # - Overall auxiliary space complexity: O(1).
        # where n = number of nodes in the linked list.

        # handle the edge case where the linked list is empty
        if head is None:
            return None

        # initialize slow and fast pointers at the head
        slow, fast = head, head

        # move fast by two nodes and slow by one node
        while fast and fast.next:

            # move slow one node forward
            slow = slow.next

            # move fast two nodes forward
            fast = fast.next.next

            # check if both pointers meet, indicating a cycle
            if slow == fast:

                # move slow back to the head
                slow = head

                # move both pointers one node at a time
                while slow != fast:

                    # move slow one node forward
                    slow = slow.next

                    # move fast one node forward
                    fast = fast.next

                # return the node where both pointers meet again
                # this node is the starting point of the cycle
                return slow

        # return None because no cycle exists
        return None
