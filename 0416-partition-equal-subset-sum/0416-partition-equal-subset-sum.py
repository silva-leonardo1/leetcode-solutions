class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total & 1:
            return False
        target = total >> 1
        target_bit = 1 << target

        bits = 1  
        for num in nums:
            bits |= bits << num
            if bits & target_bit:
                return True
        return False