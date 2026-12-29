# 206. Reverse Linked List  [Easy]
# Topics: Linked List, Recursion
# Runtime: 0 ms (beats 100%) | Memory: 20.3 MB (beats 82.9%)
# Solved in 2 min
# Submitted: 2026-12-28 17:36
# https://leetcode.com/problems/reverse-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        
        # # 1st Approach: Use a Stack to reverse a singly linked list.
        # # A stack follows the LIFO (Last In, First Out) principle.
        # # Initialize a temporary pointer to traverse the linked list.
        # # Traverse the linked list and push all node values onto the stack.
        # # Since the last node's value is pushed last, it will be popped first.
        # # Reset the temporary pointer to the head of the linked list.
        # # Traverse the linked list again and pop values from the stack.
        # # Update each node's value with the popped value.
        # # This reverses the order of values in the linked list.
        # # Finally, return the original head because the node links remain unchanged.
        # # TC: O(n)
        # # - Traversing the linked list and pushing values onto the stack: O(n).
        # # - Resetting the temporary pointer to the head: O(1).
        # # - Traversing the linked list and popping values from the stack: O(n).
        # # - Overall time complexity: O(n).
        # # SC: O(n)
        # # - Stack stores all n node values: O(n).
        # # - Only a constant number of additional pointers are used: O(1).
        # # - Overall auxiliary space complexity: O(n).
        # # where n = number of nodes in the linked list.

        # # handle the edge case where the linked list is empty
        # if head is None:
        #     return None

        # # create a temporary pointer to traverse the linked list
        # temp = head

        # # create a stack to temporarily store node values
        # stack = []

        # # iterate over the linked list and push all node values onto the stack
        # while temp is not None:

        #     # push the current node's value onto the stack
        #     stack.append(temp.val)

        #     # move to the next node
        #     temp = temp.next

        # # reset the temporary pointer to the head of the linked list
        # temp = head

        # # iterate over the linked list and update node values using the stack
        # while temp is not None:

        #     # pop the top value from the stack and update the current node
        #     temp.val = stack.pop()

        #     # move to the next node
        #     temp = temp.next

        # # return the original head with reversed node values
        # return head


        # # 2nd Approach: Use Three Pointers to reverse a singly linked list.
        # # Initialize temp to head to traverse the linked list.
        # # Initialize prev to None because the new tail node must point to None.
        # # Use three pointers: prev, temp, and front.
        # # Iterate over the linked list until temp becomes None.
        # # Store the next node of temp in front to preserve the remaining linked list.
        # # Reverse the current node's next pointer to point to prev.
        # # Move prev to temp because the current node becomes the previous node
        # # for the next iteration.
        # # Move temp to front to continue traversing the original linked list.
        # # Repeat these steps until all node pointers are reversed.
        # # At the end, prev points to the new head of the reversed linked list.
        # # Finally, return prev.
        # # TC: O(n)
        # # - Each node is visited exactly once.
        # # - Each node's next pointer is reversed in O(1) time.
        # # - Overall time complexity: O(n).
        # # SC: O(1)
        # # - Only three pointers are used: prev, temp, and front.
        # # - No additional data structures are required.
        # # - Overall auxiliary space complexity: O(1).
        # # where n = number of nodes in the linked list.

        # # handle the edge case where the linked list is empty
        # if head is None:
        #     return None

        # # initialize temp at the head of the linked list
        # temp = head

        # # initialize prev to None because the new tail must point to None
        # prev = None

        # # iterate over the linked list until all nodes are reversed
        # while temp:

        #     # store the next node in front to preserve the remaining linked list
        #     front = temp.next

        #     # reverse the current node's next pointer to point to prev
        #     temp.next = prev

        #     # move prev to the current node
        #     prev = temp

        #     # move temp to front to continue traversing the original linked list
        #     temp = front

        # # return prev because it points to the new head of the reversed linked list
        # return prev


        # 3rd Approach: Use Recursion to reverse a singly linked list.
        # Recursively reverse the linked list starting from the second node.
        # Base Case:
        # If the linked list is empty or contains only one node, return head
        # because it is already reversed.
        # Recursive Step:
        # Call reverseList recursively on head.next to reverse the remaining
        # linked list and obtain the new head.
        # Once the recursive call returns, the remaining linked list is reversed.
        # Store head.next in front to maintain a reference to the next node.
        # Make front.next point to head to reverse the connection between
        # the current node and the front node.
        # Set head.next to None to break the original connection and avoid cycles.
        # Return new_head because it points to the head of the fully reversed
        # linked list.
        # TC: O(n)
        # - Each node is visited exactly once during recursion.
        # - Each recursive call performs O(1) pointer operations.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Recursive call stack can contain up to n calls.
        # - Each recursive call uses O(1) additional space.
        # - Overall auxiliary space complexity: O(n).
        # where n = number of nodes in the linked list.

        # check the base case: linked list is empty or contains only one node
        if head is None or head.next is None:

            # return head because the linked list is already reversed
            return head

        # recursively reverse the linked list starting from the second node
        new_head = self.reverseList(head.next)

        # store the node following the current head
        front = head.next

        # make the front node point to the current head
        front.next = head

        # break the original connection to avoid forming a cycle
        head.next = None

        # return the new head of the reversed linked list
        return new_head
