class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [['.'] * n for _ in range(n)]
        ans = []

        def solve(i):
            if i == n:
                ans.append(["".join(row) for row in board])
                return

            for j in range(n):
                if not check(i, j):
                    board[i][j] = 'Q'
                    solve(i + 1)
                    board[i][j] = '.'
            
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