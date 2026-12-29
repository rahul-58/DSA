# 234. Palindrome Linked List  [Easy]
# Topics: Linked List, Two Pointers, Stack, Recursion
# Runtime: 153 ms (beats 5.04%) | Memory: 56.9 MB (beats 7.28%)
# Solved in 7 min
# Submitted: 2026-12-28 18:00
# https://leetcode.com/problems/palindrome-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    # def isPalindrome(self, head: ListNode | None) -> bool:
        
        # # 1st Approach: Use a Deque to check whether a singly linked list is a palindrome.
        # # A palindrome is a sequence that reads the same forward and backward.
        # # Initialize an empty deque to store the values of the linked list.
        # # Traverse the linked list using a temporary pointer.
        # # Push each node's value onto the deque.
        # # Since the deque stores all node values in their original order,
        # # we can use pop() to retrieve values from the end.
        # # Reset the temporary pointer to the head of the linked list.
        # # Traverse the linked list again and compare each node's value
        # # with the value popped from the end of the deque.
        # # If the values do not match, the linked list is not a palindrome,
        # # so return False.
        # # If all corresponding values match, the linked list is a palindrome,
        # # so return True.
        # # TC: O(n)
        # # - Traversing the linked list and inserting values into the deque: O(n).
        # # - Resetting the temporary pointer to head: O(1).
        # # - Traversing the linked list and comparing values: O(n).
        # # - Each deque append() and pop() operation takes O(1) time.
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - The deque stores all n node values: O(n).
        # # - Only a constant number of additional pointers are used: O(1).
        # # - Overall auxiliary space complexity: O(n).
        # # where n = number of nodes in the linked list.

        # # create a deque to store the node values
        # dq = deque()

        # # initialize a temporary pointer to traverse the linked list
        # temp = head

        # # traverse the linked list and store all node values in the deque
        # while temp:

        #     # append the current node's value to the deque
        #     dq.append(temp.val)

        #     # move temp to the next node
        #     temp = temp.next

        # # reset the temporary pointer to the head of the linked list
        # temp = head

        # # traverse the linked list and compare values with the deque
        # while temp:

        #     # pop the last value from the deque and compare it with the current node
        #     if temp.val != dq.pop():

        #         # return False if the values do not match
        #         return False

        #     # move temp to the next node
        #     temp = temp.next

        # # return True because all corresponding values matched
        # return True


    # Function to reverse a linked list using recursion
    def reverse_linked_list(self, head):

        # Check if the linked list is empty or has only one node
        if head is None or head.next is None:

            # Return the current head because no reversal is required
            return head

        # Recursively reverse the remaining linked list starting from head.next
        new_head = self.reverse_linked_list(head.next)

        # Store the next node of the current head
        front = head.next

        # Make the next node point back to the current head
        front.next = head

        # Break the original link to avoid creating a cycle
        head.next = None

        # Return the new head of the reversed linked list
        return new_head

    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # 2nd Approach: Use Slow and Fast Pointers to find the middle of the linked list,
        # then reverse the second half using recursion and compare both halves.
        # First, check if the linked list is empty or contains only one node.
        # If yes, it is a palindrome, so return True.
        # Initialize slow and fast pointers at the head of the linked list.
        # Move slow one node at a time and fast two nodes at a time.
        # Continue moving the pointers while fast.next and fast.next.next exist.
        # When the loop terminates, slow points to the middle node for an odd-length
        # linked list or the first middle node for an even-length linked list.
        # Reverse the second half starting from slow.next using recursion.
        # Store the head of the reversed second half in new_head.
        # Initialize first at head to traverse the first half.
        # Initialize second at new_head to traverse the reversed second half.
        # Compare the values of both halves node by node.
        # If any two corresponding values do not match, the linked list is not
        # a palindrome.
        # Before returning False, reverse the second half again to restore
        # the original linked list.
        # If all corresponding values match, reverse the second half again
        # to restore the original linked list and return True.
        # TC: O(n)
        # - Finding the middle using slow and fast pointers takes O(n/2).
        # - Reversing the second half using recursion takes O(n/2).
        # - Comparing both halves takes O(n/2).
        # - Restoring the second half takes O(n/2).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Recursive reversal uses a call stack proportional to the length
        #   of the second half, which requires O(n/2) space.
        # - Only a constant number of additional pointers are used: O(1).
        # - Overall auxiliary space complexity: O(n).
        # where n = number of nodes in the linked list.

        # check if the linked list is empty or contains only one node
        if head is None or head.next is None:

            # return True because an empty or single-node list is a palindrome
            return True

        # initialize slow and fast pointers at the head
        slow, fast = head, head

        # find the middle of the linked list
        while fast.next is not None and fast.next.next is not None:

            # move slow one node forward
            slow = slow.next

            # move fast two nodes forward
            fast = fast.next.next

        # reverse the second half starting from slow.next
        new_head = self.reverse_linked_list(slow.next)

        # initialize first pointer at the head of the original linked list
        first = head

        # initialize second pointer at the head of the reversed second half
        second = new_head

        # compare the first half with the reversed second half
        while second is not None:

            # compare the values of the corresponding nodes
            if first.val != second.val:

                # reverse the second half again to restore the original linked list
                self.reverse_linked_list(new_head)

                # return False because the values do not match
                return False

            # move first one node forward
            first = first.next

            # move second one node forward
            second = second.next

        # reverse the second half again to restore the original linked list
        self.reverse_linked_list(new_head)

        # return True because all corresponding values matched
        return True
