class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        target = sum(nums)
        n = len(nums)
        
        if target % 2 != 0:
            return False
        else:
            target = target // 2

        dp = [0] * (target + 1)
        for i in range(1, len(nums)):
            for j in range(target, nums[i-1] - 1, -1):
                if nums[i-1] <= j:
                    diff = j - nums[i-1]
                    dp[j] = max(dp[j], nums[i-1] + dp[diff])
            if dp[target] == target:
                return True
        return False

