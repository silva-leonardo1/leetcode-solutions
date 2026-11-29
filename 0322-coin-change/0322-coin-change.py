class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0

        dp = [float("inf")] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            aux = float("inf")
            for k in range(len(coins)):
                if i >= coins[k]:
                    n = i - coins[k]
                    abc = dp[n]
                    aux = min(aux, abc)
            dp[i] = aux + 1
        return dp[-1] if dp[-1] != float("inf") else -1
