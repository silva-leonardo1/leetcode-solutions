class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        r, c = len(grid), len(grid[0])
        dp = [[float("inf")] * c for _ in range(r)]
        dp[0][0] = 0

        for i in range(r):
            for j in range(c):
                for nr, nc in (i - 1, j), (i, j - 1):
                    print(r, c, i, j)
                    if (0 <= nr < r and 0 <= nc < c):
                        dp[i][j] = min(dp[i][j], dp[nr][nc])
                dp[i][j] += grid[i][j]
        return dp[-1][-1]
                    
