# 211. Design Add and Search Words Data Structure  [Medium]
# Topics: String, Depth-First Search, Design, Trie
# Runtime: 1044 ms (beats 75.02%) | Memory: 67.6 MB (beats 62.51%)
# Solved in 16 min
# Submitted: 2026-12-30 17:05
# https://leetcode.com/problems/design-add-and-search-words-data-structure/

class TrieNode:

    def __init__(self):
        self.children = {}
        self.isEnd = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    # 1st Approach: Use a Trie (Prefix Tree) with DFS / Backtracking
    # to support word insertion and wildcard searching.
    # Each TrieNode stores its children in a dictionary.
    # The isEnd flag indicates whether a complete word ends at the current node.
    #
    # addWord():
    # Start traversing from the root node.
    # For every character, check if it exists in the children dictionary.
    # If it does not exist, create a new TrieNode.
    # Move to the corresponding child node.
    # After processing all characters, mark the current node as the end of a word.
    #
    # search():
    # Use DFS recursively to search for the given word.
    # If the current character is a regular character, check whether it exists
    # in the children dictionary and continue traversing that child.
    # If the current character is '.', explore every available child node
    # because the wildcard can match any character.
    # If all characters are processed, return True only if the current node
    # marks the end of a complete word.
    #
    # TC:
    # - addWord(): O(n), where n = len(word).
    # - search(): O(n) without wildcards.
    # - search(): O(26^n) worst case with wildcards.
    # - Dictionary lookup and insertion take O(1) average time.
    #
    # SC:
    # - addWord(): O(n) worst case for creating new TrieNodes.
    # - search(): O(n) for the recursive DFS call stack.
    # where n = len(word) and the Trie supports 26 lowercase English letters.

    def addWord(self, word: str) -> None:

        # start traversing from the root node
        curr = self.root

        # iterate over every character in the word
        for ch in word:

            # check if the character does not exist in the children dictionary
            if ch not in curr.children:

                # create a new TrieNode for the character
                curr.children[ch] = TrieNode()

            # move to the child node
            curr = curr.children[ch]

        # mark the current node as the end of the word
        curr.isEnd = True

    def search(self, word: str) -> bool:

        # define a recursive DFS function to search the Trie
        def dfs(index, curr):

            # check if all characters have been processed
            if index == len(word):

                # return whether the current node marks the end of a word
                return curr.isEnd

            # get the current character
            ch = word[index]

            # check if the current character is a wildcard
            if ch == '.':

                # explore every possible child node
                for child in curr.children.values():

                    # recursively search the next character
                    if dfs(index + 1, child):

                        # return True if a valid word is found
                        return True

                # return False if no valid path is found
                return False

            # check if the character does not exist in the Trie
            if ch not in curr.children:

                # return False because no matching path exists
                return False

            # recursively search the next character
            return dfs(index + 1, curr.children[ch])

        # start DFS from the root node at index 0
        return dfs(0, self.root)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
