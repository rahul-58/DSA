# 208. Implement Trie (Prefix Tree)  [Medium]
# Topics: Hash Table, String, Design, Trie
# Runtime: 95 ms (beats 5.79%) | Memory: 36.9 MB (beats 9.6%)
# Solved in 7 min
# Submitted: 2026-12-29 12:08
# https://leetcode.com/problems/implement-trie-prefix-tree/

class Node:

    def __init__(self):

        # initialize an array of size 26 to store links to child nodes
        # each index represents a lowercase English letter from 'a' to 'z'
        self.links = [None] * 26

        # initialize a flag to indicate whether this node marks the end of a word
        self.flag = False

    # check whether a child node exists for the given character
    def containsKey(self, ch):

        # calculate the index corresponding to the character
        # return True if a child node exists at that index
        return self.links[ord(ch) - ord('a')] is not None

    # insert a new child node for the given character
    def put(self, ch, node):

        # calculate the index corresponding to the character
        # store the child node at that index
        self.links[ord(ch) - ord('a')] = node

    # retrieve the child node corresponding to the given character
    def get(self, ch):

        # return the child node at the character's corresponding index
        return self.links[ord(ch) - ord('a')]

    # mark the current node as the end of a word
    def setEnd(self):

        # update the end-of-word flag to True
        self.flag = True

    # check whether the current node marks the end of a word
    def isEnd(self):

        # return the end-of-word flag
        return self.flag


class Trie:

    def __init__(self):

        # initialize the Trie with an empty root node
        self.root = Node()

    # 1st Operation: Insert a word into the Trie.
    # Start traversing from the root node.
    # For each character in the word:
    # - Check whether a child node exists for the character.
    # - If not, create a new node and connect it to the current node.
    # - Move to the corresponding child node.
    # After processing all characters, mark the last node as the end of a word.
    # TC: O(n)
    # - Each character is processed exactly once: O(n).
    # SC: O(n)
    # - In the worst case, n new nodes are created: O(n).
    # where n = length of the word.

    def insert(self, word: str) -> None:

        # initialize the current node with the root node
        node = self.root

        # iterate over each character in the word
        for ch in word:

            # create a new node if the character does not exist
            if not node.containsKey(ch):
                node.put(ch, Node())

            # move to the corresponding child node
            node = node.get(ch)

        # mark the last node as the end of the word
        node.setEnd()

    # 2nd Operation: Search for a complete word in the Trie.
    # Start traversing from the root node.
    # For each character in the word:
    # - Check whether a child node exists for the character.
    # - If not, the word does not exist in the Trie.
    # - Otherwise, move to the corresponding child node.
    # After processing all characters, check whether the last node
    # marks the end of a word.
    # TC: O(n)
    # - Each character is processed exactly once: O(n).
    # SC: O(1)
    # - Only a constant amount of additional space is used.
    # where n = length of the word.

    def search(self, word: str) -> bool:

        # initialize the current node with the root node
        node = self.root

        # iterate over each character in the word
        for ch in word:

            # return False if the character does not exist
            if not node.containsKey(ch):
                return False

            # move to the corresponding child node
            node = node.get(ch)

        # return True only if the last node marks the end of a word
        return node.isEnd()

    # 3rd Operation: Check whether any word in the Trie starts with a prefix.
    # Start traversing from the root node.
    # For each character in the prefix:
    # - Check whether a child node exists for the character.
    # - If not, no word starts with the given prefix.
    # - Otherwise, move to the corresponding child node.
    # If all characters are found, the prefix exists in the Trie.
    # TC: O(n)
    # - Each character is processed exactly once: O(n).
    # SC: O(1)
    # - Only a constant amount of additional space is used.
    # where n = length of the prefix.

    def startsWith(self, prefix: str) -> bool:

        # initialize the current node with the root node
        node = self.root

        # iterate over each character in the prefix
        for ch in prefix:

            # return False if the character does not exist
            if not node.containsKey(ch):
                return False

            # move to the corresponding child node
            node = node.get(ch)

        # return True if all prefix characters are found
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
