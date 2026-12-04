from collections import deque
class TrieNode():
    __slots__ = ("word", "children")

    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        #Add words to Trie
        self.root = TrieNode()
        for word in words:
            current = self.root
            for ch in word:
                if ch not in current.children:
                    current.children[ch] = TrieNode()
                current = current.children[ch]
            current.word = word

        #DFS
        rows, columns = len(board), len(board[0])
        ans = []

        def dfs(r, c, parent):
            ch = board[r][c]
            nxt = parent.children[ch]

            if nxt.word is not None:
                ans.append(nxt.word)
                nxt.word = None
            
            board[r][c] = "#"

            if not nxt.children:
                del parent.children[ch]
            
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < rows and 0 <= nc < columns) and board[nr][nc] in nxt.children:
                    dfs(nr, nc, nxt)

            board[r][c] = ch

        for row in range(rows):
            for col in range(columns):
                if board[row][col] in self.root.children:
                    dfs(row, col, self.root)
        return ans



            
                    


        