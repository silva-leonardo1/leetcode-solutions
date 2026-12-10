class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i
        for old, new in operations:
            nums[d[old]] = new
            r = d.pop(old)
            d[new] = r
        return nums