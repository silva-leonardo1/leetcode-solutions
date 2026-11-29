class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        r, c = len(grid), len(grid[0])
        dp = [[float("inf")] * c for _ in range(r)]
        dp[0][0] = 0

        for i in range(r):
            for j in range(c):
                if i - 1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i-1][j])
                if j - 1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i][j-1])
                dp[i][j] += grid[i][j]
        return dp[-1][-1]
                    
