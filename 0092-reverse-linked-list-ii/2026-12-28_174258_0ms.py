# 92. Reverse Linked List II  [Medium]
# Topics: Linked List
# Runtime: 0 ms (beats 100%) | Memory: 19.3 MB (beats 60.63%)
# Solved in 6 min
# Submitted: 2026-12-28 17:42
# https://leetcode.com/problems/reverse-linked-list-ii/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        
        # 1st Approach: Use Three Pointers to reverse a sublist within a singly linked list.
        # Divide the linked list into three parts:
        # 1) Nodes before position left.
        # 2) Nodes from position left to right, which need to be reversed.
        # 3) Nodes after position right.
        # First, check if left == right. If yes, no reversal is required,
        # so return the original head.
        # Initialize prev to None and curr to head to traverse the linked list.
        # Use a counter n starting from 1 to track the current node's position.
        # Traverse the linked list until reaching the left position.
        # During traversal, move prev to curr and curr to curr.next.
        # Once the left position is reached, store prev in left_prev
        # because it represents the node immediately before the sublist.
        # Store curr in left_node because it will become the tail of the
        # reversed sublist after reversal.
        # Reset prev to None to start reversing the sublist independently.
        # Reverse the nodes from position left to right using three pointers:
        # prev, curr, and nxt.
        # Store curr.next in nxt to preserve the remaining linked list.
        # Reverse curr.next to point to prev.
        # Move prev to curr and curr to nxt.
        # Increment the counter and continue until position right is reversed.
        # After reversing the sublist, reconnect the reversed portion:
        # If left_prev exists, connect left_prev.next to prev,
        # which is the new head of the reversed sublist.
        # Otherwise, update head to prev because reversal starts at the head.
        # Finally, connect left_node.next to curr, which points to the node
        # immediately after the reversed sublist.
        # Return head as the head of the modified linked list.
        # TC: O(n)
        # - Traversing to the left position takes O(n) in the worst case.
        # - Reversing the sublist from left to right takes O(n) in the worst case.
        # - Reconnecting the reversed sublist takes O(1).
        # - Overall time complexity: O(n).
        # SC: O(1)
        # - Only a constant number of pointers and variables are used.
        # - No additional data structures are required.
        # - Overall auxiliary space complexity: O(1).
        # where n = number of nodes in the linked list.

        # check if left and right are the same
        if left == right:

            # no reversal is required, so return the original head
            return head

        # initialize prev to None and curr to the head
        prev, curr = None, head

        # initialize the node position counter starting from 1
        n = 1

        # traverse the linked list until reaching the left position
        while curr and n < left:

            # move prev to the current node
            prev = curr

            # move curr to the next node
            curr = curr.next

            # increment the node position counter
            n += 1

        # store the node immediately before the left position
        left_prev = prev

        # store the node at the left position
        # this node will become the tail after reversal
        left_node = curr

        # reset prev to None to start reversing the sublist
        prev = None

        # reverse the nodes from position left to right
        while curr and n <= right:

            # store the next node of curr to preserve the remaining linked list
            nxt = curr.next

            # reverse the current node's next pointer to point to prev
            curr.next = prev

            # move prev to the current node
            prev = curr

            # move curr to nxt to continue traversing the sublist
            curr = nxt

            # increment the node position counter
            n += 1

        # check if there is a node before the reversed sublist
        if left_prev:

            # connect the previous node to the new head of the reversed sublist
            left_prev.next = prev

        else:

            # update head because the reversal starts at the first node
            head = prev

        # connect the tail of the reversed sublist to the remaining linked list
        left_node.next = curr

        # return the head of the modified linked list
        return head
