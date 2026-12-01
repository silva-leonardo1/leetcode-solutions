from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)

        for t in range(0, 9, 3):
            for r in range(0, 9, 3):
                
                txt = set()
                for i in range(t, t+3):
                    for j in range(r, r+3):
                        if board[i][j] in rows[i] or board[i][j] in columns[j] or board[i][j] in txt:
                            return False
                        if board[i][j] != ".":
                            rows[i].add(board[i][j])
                            columns[j].add(board[i][j])
                            txt.add(board[i][j])
        return True