class Solution:
    def rob(self, nums: list[int]) -> int:
        total = nums[0]
        high = [nums[0]]

        for i in range(1, len(nums)):
            if i >= 2:
                if nums[i] + high[-2] > total:
                    high.append(nums[i] + high[-2])
                    total = high[-1]
                else:
                    high.append(high[-1])
            else:    
                high.append(max(nums[i], high[-1]))
                total = high[-1]
        return total         
                        