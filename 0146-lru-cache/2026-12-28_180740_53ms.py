# 146. LRU Cache  [Medium]
# Topics: Hash Table, Linked List, Design, Doubly-Linked List
# Runtime: 53 ms (beats 52.54%) | Memory: 29.4 MB (beats 17.35%)
# Solved in 7 min
# Submitted: 2026-12-28 18:07
# https://leetcode.com/problems/lru-cache/

from collections import deque

# Class for Doubly Linked List
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:

    # 1st Approach: Using HashMap and Deque to implement LRU Cache.
    # Use a dictionary to store key-value pairs and a deque to maintain
    # the order of keys based on their usage.
    # The rightmost element of the deque represents the most recently used key.
    # The leftmost element represents the least recently used key.
    # For the get() operation:
    # - Check if the key exists in the dictionary.
    # - If the key does not exist, return -1.
    # - If the key exists, remove it from the deque and append it to the right
    #   to mark it as the most recently used key.
    # - Return the corresponding value from the dictionary.
    # For the put() operation:
    # - If the key already exists, update its value and move it to the right
    #   of the deque to mark it as most recently used.
    # - If the key does not exist and the cache is at capacity, remove the
    #   leftmost key from the deque and delete it from the dictionary.
    # - Insert the new key-value pair into the dictionary and append the key
    #   to the right of the deque.
    # TC: O(n) for get() and put()
    # - Dictionary lookup, insertion, update, and deletion take O(1) average time.
    # - deque.remove(key) takes O(n) time because it searches for the key.
    # - popleft() and append() take O(1) time.
    # - Overall time complexity: O(n) for both get() and put().
    # SC: O(capacity)
    # - Dictionary stores up to capacity key-value pairs.
    # - Deque stores up to capacity keys.
    # - Overall auxiliary space complexity: O(capacity).

    # def __init__(self, capacity: int):
    #
    #     # initialize the dictionary to store key-value pairs
    #     self.cache = {}
    #
    #     # initialize the maximum capacity of the cache
    #     self.capacity = capacity
    #
    #     # create a deque to maintain the usage order of keys
    #     self.queue = deque()
    #
    # def get(self, key: int) -> int:
    #
    #     # check if the key exists in the cache
    #     if key not in self.cache:
    #
    #         # return -1 if the key is not present
    #         return -1
    #
    #     # remove the key from its current position in the deque
    #     self.queue.remove(key)
    #
    #     # append the key to the right to mark it as most recently used
    #     self.queue.append(key)
    #
    #     # return the value associated with the key
    #     return self.cache[key]
    #
    # def put(self, key: int, value: int) -> None:
    #
    #     # check if the key already exists in the cache
    #     if key in self.cache:
    #
    #         # update the value associated with the existing key
    #         self.cache[key] = value
    #
    #         # remove the key from its current position in the deque
    #         self.queue.remove(key)
    #
    #     # check if the key is new and the cache has reached its capacity
    #     elif len(self.cache) == self.capacity:
    #
    #         # remove the least recently used key from the left of the deque
    #         oldest_key = self.queue.popleft()
    #
    #         # delete the least recently used key from the dictionary
    #         del self.cache[oldest_key]
    #
    #     # insert or update the key-value pair in the dictionary
    #     self.cache[key] = value
    #
    #     # append the key to the right to mark it as most recently used
    #     self.queue.append(key)


    ################################################################################

    # 2nd Approach: Using HashMap (key -> Node) and Doubly Linked List (DLL).
    # This is the optimal approach to implement an LRU Cache.
    # Use a dictionary to store key-node pairs for O(1) average lookup.
    # Use a doubly linked list to maintain the usage order of nodes.
    # Create two dummy nodes: head and tail.
    # The head represents the most recently used end of the DLL.
    # The tail represents the least recently used end of the DLL.
    # The node immediately after head is the most recently used node.
    # The node immediately before tail is the least recently used node.
    # For the get() operation:
    # - Check if the key exists in the dictionary.
    # - If the key does not exist, return -1.
    # - If the key exists, retrieve its node from the dictionary.
    # - Remove the node from its current position in the DLL.
    # - Insert the node immediately after head to mark it as most recently used.
    # - Return the node's value.
    # For the put() operation:
    # - If the key already exists, update its value and move its node after head.
    # - If the key does not exist, check whether the cache has reached capacity.
    # - If the cache is full, remove the node immediately before tail because
    #   it represents the least recently used node.
    # - Delete the evicted node's key from the dictionary.
    # - Create a new node and insert it into the dictionary.
    # - Add the new node immediately after head to mark it as most recently used.
    # TC: O(1) for both get() and put()
    # - Dictionary lookup, insertion, update, and deletion take O(1) average time.
    # - Removing a node from the DLL takes O(1) time.
    # - Adding a node after head takes O(1) time.
    # - Overall time complexity: O(1) average for both get() and put().
    # SC: O(capacity)
    # - Dictionary stores up to capacity key-node pairs.
    # - Doubly linked list stores up to capacity nodes, excluding two dummy nodes.
    # - Overall auxiliary space complexity: O(capacity).

    def __init__(self, capacity: int):

        # initialize the maximum capacity of the cache
        self.capacity = capacity

        # create a dictionary to store key-node pairs
        self.cache = {}

        # create dummy head and tail nodes for the doubly linked list
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        # connect the dummy head and tail nodes
        self.head.next = self.tail
        self.tail.prev = self.head

    # function to remove a node from the doubly linked list
    def removeNode(self, node: Node):

        # store the previous node of the current node
        prev_node = node.prev

        # store the next node of the current node
        next_node = node.next

        # connect the previous node to the next node
        prev_node.next = next_node

        # connect the next node to the previous node
        next_node.prev = prev_node

    # function to insert a node immediately after the dummy head
    def addNode(self, node: Node):

        # connect the new node to the node currently after head
        node.next = self.head.next

        # connect the new node to the dummy head
        node.prev = self.head

        # update the previous pointer of the node currently after head
        self.head.next.prev = node

        # update the next pointer of head to the new node
        self.head.next = node

    def get(self, key: int) -> int:

        # check if the key exists in the dictionary
        if key in self.cache:

            # retrieve the corresponding node from the dictionary
            node = self.cache[key]

            # remove the node from its current position in the DLL
            self.removeNode(node)

            # insert the node immediately after head to mark it as most recently used
            self.addNode(node)

            # return the value stored in the node
            return node.value

        # return -1 if the key does not exist in the cache
        return -1

    def put(self, key: int, value: int) -> None:

        # check if the key already exists in the dictionary
        if key in self.cache:

            # retrieve the existing node from the dictionary
            node = self.cache[key]

            # update the value of the existing node
            node.value = value

            # remove the node from its current position in the DLL
            self.removeNode(node)

            # insert the updated node immediately after head
            # to mark it as most recently used
            self.addNode(node)

        # if the key does not exist in the dictionary
        else:

            # check if the cache has reached its maximum capacity
            if len(self.cache) == self.capacity:

                # retrieve the least recently used node (node before tail)
                lru = self.tail.prev

                # remove the least recently used key from the dictionary
                del self.cache[lru.key]

                # remove the least recently used node from the DLL
                self.removeNode(lru)

            # create a new node with the given key and value
            newNode = Node(key, value)

            # store the key-node pair in the dictionary
            self.cache[key] = newNode

            # insert the new node immediately after head
            # to mark it as most recently used
            self.addNode(newNode)


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key, value)
