class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dic = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in dic:
                return [i, dic[diff]]
            dic[nums[i]] = i
