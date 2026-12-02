class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [['.'] * n for _ in range(n)]
        ans, path = [], []

        def solve(start):
            for i in range(start, n):
                for j in range(n):
                    if not check(i, j):
                           
                        board[i][j] = 'Q'
                        if i == n - 1:
                            ans.append(["".join(row) for row in board])
                        solve(i + 1)
                        board[i][j] = '.'
                return
        
        def check(x, y):
            for di, dj in ((-1, 0), (-1, -1), (-1, +1)):
                i = x
                j = y

                while 0 <= i and 0 <= j < n:
                    if board[i][j] == 'Q':
                        return True
                    i += di
                    j += dj
            return False
        solve(0)
        return ans