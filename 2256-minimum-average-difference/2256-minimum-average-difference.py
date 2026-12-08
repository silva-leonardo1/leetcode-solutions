class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        reverse_sum = nums.copy()
        n = len(nums)
        ans = [float("inf")] * n
        best = 0
    
        for i in range(n-2, -1, -1):
            reverse_sum[i] += reverse_sum[i+1]
        
        for i in range(n):
            if i > 0:
                nums[i] += nums[i-1]
            left_avg = nums[i] // (i + 1)
            right_avg = reverse_sum[i+1] // (n - (i + 1)) if i < n - 1 else 0
            ans[i] = abs(left_avg - right_avg)
            if ans[i] < ans[best]:
                best = i
        return best