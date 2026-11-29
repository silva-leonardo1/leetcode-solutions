class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
            maxsub = 0
            dp = [1] * len(nums)
            for i in range(len(nums)):
                aux = i
                while aux >= 0:
                    if nums[i] > nums[aux]:
                        dp[i] = max(dp[i], dp[aux]+1)
                    aux -= 1
                maxsub = max(maxsub, dp[i])
            return maxsub