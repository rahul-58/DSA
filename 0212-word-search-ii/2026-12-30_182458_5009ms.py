# 212. Word Search II  [Hard]
# Topics: Array, String, Backtracking, Trie, Matrix
# Runtime: 5009 ms (beats 42.52%) | Memory: 21.9 MB (beats 5.77%)
# Solved in 5 min
# Submitted: 2026-12-30 18:24
# https://leetcode.com/problems/word-search-ii/

# class TrieNode:

#     def __init__(self):

#         # initialize a dictionary to store character-to-TrieNode mappings
#         self.children = {}

#         # initialize a boolean to mark the end of a complete word
#         self.isWord = False

#     # define a function to insert a word into the Trie
#     def addWord(self, word):

#         # start traversing from the current TrieNode
#         curr = self

#         # iterate over each character in the word
#         for ch in word:

#             # check if the character does not exist in the current node
#             if ch not in curr.children:

#                 # create a new TrieNode for the character
#                 curr.children[ch] = TrieNode()

#             # move to the TrieNode corresponding to the current character
#             curr = curr.children[ch]

#         # mark the current node as the end of a complete word
#         curr.isWord = True


# class Solution:
#     def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

#         # 1st Approach: Use a Trie and DFS (Depth-First Search) with Backtracking
#         # to efficiently find all words from the given word list that exist on the board.
#         # First, build a Trie by inserting all words from the input word list.
#         # Each TrieNode stores its children and a boolean indicating whether a
#         # complete word ends at that node.
#         # Treat each board cell as a starting point for DFS.
#         # For every cell, check whether its character exists in the current TrieNode.
#         # If the character does not exist in the Trie, stop exploring that path
#         # because no word in the Trie can be formed using that prefix.
#         # Otherwise, move to the corresponding TrieNode and continue DFS.
#         # Explore all four neighboring directions: up, down, left, and right.
#         # Maintain a visited set to ensure that the same board cell is not used
#         # more than once in a single word.
#         # Whenever we reach a TrieNode marked as the end of a word, add the
#         # current word to the result set.
#         # Use a set to avoid adding duplicate words to the result.
#         # After exploring all four directions, backtrack by removing the current
#         # cell from the visited set so it can be used in other paths.
#         # Start DFS from every cell on the board to find all possible words.
#         # TC: O(W * L + M * N * 4^L * L)
#         # - Build the Trie by inserting W words of maximum length L: O(W * L).
#         # - Iterate over every cell in the board: O(M * N).
#         # - From each cell, DFS explores up to 4 possible directions at each step.
#         # - The maximum DFS depth is L because no word can exceed the maximum word length.
#         # - Generating and checking paths can take up to O(4^L * L) per starting cell.
#         # - Overall time complexity: O(W * L + M * N * 4^L * L).
#         # SC: O(W * L + L)
#         # - Trie requires O(W * L) space in the worst case.
#         # - Visited set requires O(L) space for the current DFS path.
#         # - Recursive DFS call stack requires O(L) space.
#         # - Result set can store up to W words, requiring additional output space.
#         # - Overall auxiliary space, excluding the result set: O(W * L + L).
#         # where W = number of words, L = maximum word length,
#         # M = number of rows, and N = number of columns in the board.

#         # get the number of rows and columns in the board
#         rows, cols = len(board), len(board[0])

#         # create a set to track visited cells and a set to store unique results
#         visit, res = set(), set()

#         # create a root node for the Trie
#         root = TrieNode()

#         # iterate over all words to build the Trie
#         for w in words:

#             # insert the current word into the Trie
#             root.addWord(w)

#         # define a recursive DFS function to explore the board
#         def dfs(r, c, node, word):

#             # check if the current cell is out of bounds
#             # or has already been visited
#             # or its character does not exist in the current TrieNode
#             if (r < 0 or r == rows or c < 0 or c == cols or
#                 (r, c) in visit or board[r][c] not in node.children):

#                 # stop exploring the current path
#                 return

#             # mark the current cell as visited
#             visit.add((r, c))

#             # move to the TrieNode corresponding to the current character
#             node = node.children[board[r][c]]

#             # append the current character to the current word
#             word += board[r][c]

#             # check if the current TrieNode marks the end of a complete word
#             if node.isWord:

#                 # add the word to the result set to avoid duplicates
#                 res.add(word)

#             # explore the cell directly above the current cell
#             dfs(r - 1, c, node, word)

#             # explore the cell directly below the current cell
#             dfs(r + 1, c, node, word)

#             # explore the cell to the left of the current cell
#             dfs(r, c - 1, node, word)

#             # explore the cell to the right of the current cell
#             dfs(r, c + 1, node, word)

#             # backtrack by removing the current cell from the visited set
#             visit.remove((r, c))

#         # iterate over every cell in the board as a starting point
#         for r in range(rows):
#             for c in range(cols):

#                 # start DFS from the current cell using the Trie root
#                 dfs(r, c, root, "")

#         # convert the result set into a list and return all unique words
#         return list(res)


class TrieNode:

    def __init__(self):

        # initialize a dictionary to store character-to-TrieNode mappings
        self.children = {}

        # initialize a boolean to mark the end of a complete word
        self.isWord = False


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        # 2nd Approach: Same as above but with a slight space optimization
        # Use a Trie and DFS (Depth-First Search) with Backtracking
        # to find all words from the given word list that exist on the board.
        # This approach is similar to the previous approach but uses in-place
        # marking instead of a separate visited set to track visited cells.
        # First, build a Trie by inserting all words from the input word list.
        # Each TrieNode stores its children and a boolean indicating whether a
        # complete word ends at that node.
        # Treat each board cell as a starting point for DFS.
        # For every cell, check whether its character exists in the current TrieNode.
        # If the character does not exist in the Trie, stop exploring that path
        # because no word in the Trie can be formed using that prefix.
        # Otherwise, move to the corresponding TrieNode and continue DFS.
        # Explore all four neighboring directions: up, down, left, and right.
        # Temporarily replace the current board cell with '#' to mark it as visited
        # and prevent using the same cell more than once in a single word.
        # Whenever we reach a TrieNode marked as the end of a word, add the
        # current word to the result set to avoid duplicates.
        # After exploring all four directions, restore the original character
        # in the board to backtrack and allow the cell to be used in other paths.
        # Start DFS from every cell on the board to find all possible words.
        # TC: O(W * L + M * N * 4^L * L)
        # - Build the Trie by inserting W words of maximum length L: O(W * L).
        # - Iterate over every cell in the board: O(M * N).
        # - From each cell, DFS explores up to 4 possible directions at each step.
        # - The maximum DFS depth is L because no word can exceed the maximum word length.
        # - Generating and checking paths can take up to O(4^L * L) per starting cell.
        # - Overall time complexity: O(W * L + M * N * 4^L * L).
        # SC: O(W * L + L)
        # - Trie requires O(W * L) space in the worst case.
        # - Recursive DFS call stack requires O(L) space.
        # - In-place marking eliminates the need for a separate visited set.
        # - Result set can store up to W words, requiring additional output space.
        # - Overall auxiliary space, excluding the result set: O(W * L + L).
        # where W = number of words, L = maximum word length,
        # M = number of rows, and N = number of columns in the board.

        # get the number of rows and columns in the board
        rows, cols = len(board), len(board[0])

        # create a set to store unique words found on the board
        res = set()

        # create a root node for the Trie
        root = TrieNode()

        # iterate over all words to build the Trie
        for word in words:

            # start traversing from the root node
            curr = root

            # iterate over every character in the current word
            for ch in word:

                # check if the character does not exist in the current node
                if ch not in curr.children:

                    # create a new TrieNode for the character
                    curr.children[ch] = TrieNode()

                # move to the TrieNode corresponding to the current character
                curr = curr.children[ch]

            # mark the current node as the end of a complete word
            curr.isWord = True

        # define a recursive DFS function to explore the board
        def dfs(r, c, node, word):

            # check if the current cell is out of bounds
            # or has already been visited
            # or its character does not exist in the current TrieNode
            if (r < 0 or r >= rows or c < 0 or c >= cols or
                board[r][c] == '#' or board[r][c] not in node.children):

                # stop exploring the current path
                return

            # save the original character of the current cell
            ch = board[r][c]

            # temporarily mark the current cell as visited
            board[r][c] = '#'

            # move to the TrieNode corresponding to the current character
            node = node.children[ch]

            # append the current character to the current word
            word += ch

            # check if the current TrieNode marks the end of a complete word
            if node.isWord:

                # add the word to the result set to avoid duplicates
                res.add(word)

            # explore the cell directly above the current cell
            dfs(r - 1, c, node, word)

            # explore the cell directly below the current cell
            dfs(r + 1, c, node, word)

            # explore the cell to the left of the current cell
            dfs(r, c - 1, node, word)

            # explore the cell to the right of the current cell
            dfs(r, c + 1, node, word)

            # restore the original character to backtrack
            board[r][c] = ch

        # iterate over every cell in the board as a starting point
        for r in range(rows):
            for c in range(cols):

                # start DFS from the current cell using the Trie root
                dfs(r, c, root, "")

        # convert the result set into a list and return all unique words
        return list(res)
