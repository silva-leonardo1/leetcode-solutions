class Solution:
    def totalNQueens(self, n: int) -> int:
        count = 0
        cols, diag1, diag2 = set(), set(), set()

        def solve(i):
            nonlocal count
            if i == n:
                count += 1
                return
            
            for j in range(n):
                if j not in cols and i - j not in diag1 and i + j not in diag2:
                    cols.add(j)
                    diag1.add(i-j)
                    diag2.add(i+j)

                    solve(i+1)
                    cols.remove(j)
                    diag1.remove(i-j)
                    diag2.remove(i+j)
        solve(0)
        return count
            
