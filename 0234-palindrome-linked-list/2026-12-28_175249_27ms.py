# 234. Palindrome Linked List  [Easy]
# Topics: Linked List, Two Pointers, Stack, Recursion
# Runtime: 27 ms (beats 72.14%) | Memory: 53.7 MB (beats 13.58%)
# Solved in 2 min
# Submitted: 2026-12-28 17:52
# https://leetcode.com/problems/palindrome-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        
        # 1st Approach: Use a Deque to check whether a singly linked list is a palindrome.
        # A palindrome is a sequence that reads the same forward and backward.
        # Initialize an empty deque to store the values of the linked list.
        # Traverse the linked list using a temporary pointer.
        # Push each node's value onto the deque.
        # Since the deque stores all node values in their original order,
        # we can use pop() to retrieve values from the end.
        # Reset the temporary pointer to the head of the linked list.
        # Traverse the linked list again and compare each node's value
        # with the value popped from the end of the deque.
        # If the values do not match, the linked list is not a palindrome,
        # so return False.
        # If all corresponding values match, the linked list is a palindrome,
        # so return True.
        # TC: O(n)
        # - Traversing the linked list and inserting values into the deque: O(n).
        # - Resetting the temporary pointer to head: O(1).
        # - Traversing the linked list and comparing values: O(n).
        # - Each deque append() and pop() operation takes O(1) time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - The deque stores all n node values: O(n).
        # - Only a constant number of additional pointers are used: O(1).
        # - Overall auxiliary space complexity: O(n).
        # where n = number of nodes in the linked list.

        # create a deque to store the node values
        dq = deque()

        # initialize a temporary pointer to traverse the linked list
        temp = head

        # traverse the linked list and store all node values in the deque
        while temp:

            # append the current node's value to the deque
            dq.append(temp.val)

            # move temp to the next node
            temp = temp.next

        # reset the temporary pointer to the head of the linked list
        temp = head

        # traverse the linked list and compare values with the deque
        while temp:

            # pop the last value from the deque and compare it with the current node
            if temp.val != dq.pop():

                # return False if the values do not match
                return False

            # move temp to the next node
            temp = temp.next

        # return True because all corresponding values matched
        return True
