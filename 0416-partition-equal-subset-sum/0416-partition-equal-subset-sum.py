class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        target = sum(nums)
        if target % 2 != 0:
            return False
        else:
            target = target // 2

        dp = [0] * (target + 1)
        for num in nums:
            for j in range(target, num - 1, -1):
                if num <= j:
                    dp[j] = max(dp[j], num + dp[j - num])
            if dp[target] == target:
                return True
        return False

