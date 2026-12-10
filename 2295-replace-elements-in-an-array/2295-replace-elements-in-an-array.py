class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {val: i for i, val in enumerate(nums)}
        for old, new in operations:
            i = d[old]
            nums[i] = new
            d[new] = i
        return nums