# 141. Linked List Cycle  [Easy]
# Topics: Hash Table, Linked List, Two Pointers, Floyd's Cycle Finding Algorithm
# Runtime: 59 ms (beats 27.79%) | Memory: 23 MB (beats 5.58%)
# Solved in 1 min
# Submitted: 2026-12-28 17:45
# https://leetcode.com/problems/linked-list-cycle/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        # 1st Approach: Use a Hash Set to detect a cycle in a singly linked list.
        # Traverse the linked list using a temporary pointer.
        # Initialize an empty set to keep track of previously visited nodes.
        # Iterate over the linked list until temp becomes None.
        # For every node, check whether it already exists in the set.
        # If the current node is already present in the set, it means
        # we have visited this node before, indicating that a cycle exists.
        # In this case, return True.
        # Otherwise, add the current node to the set to mark it as visited.
        # Move temp to the next node and continue traversing.
        # If temp becomes None, the linked list has been traversed completely
        # without encountering any previously visited node.
        # Therefore, no cycle exists, and we return False.
        # TC: O(n)
        # - Each node is visited at most once.
        # - Set insertion and lookup take O(1) average time.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - The set stores up to n unique nodes.
        # - Overall auxiliary space complexity: O(n).
        # where n = number of unique nodes in the linked list.

        # handle the edge case where the linked list is empty
        if head is None:

            # return False because an empty linked list cannot contain a cycle
            return False

        # initialize a temporary pointer to traverse the linked list
        temp = head

        # create a set to keep track of previously visited nodes
        node_set = set()

        # traverse the linked list until temp becomes None
        while temp:

            # check if the current node has already been visited
            if temp in node_set:

                # return True because revisiting a node indicates a cycle
                return True

            # add the current node to the set to mark it as visited
            node_set.add(temp)

            # move temp to the next node
            temp = temp.next

        # return False because the linked list contains no cycle
        return False
