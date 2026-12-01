class Solution:
    def splitArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return abs(nums[0])
        if len(nums) == 2:
            return abs(nums[0] + nums[1])
        
        p = set()
        np = set()
        for i in range(2, len(nums)):
            if i in np:
                continue
            y = 2
            x = 0
            while x <= len(nums):
                x = i*y
                y += 1
                np.add(x)
            p.add(i)
        
        a = [nums[2]]
        b = [nums[0]]

        for i in range(1, len(nums)):
            if i == 2:
                continue
            if i in p:
                a.append(nums[i] + a[-1])
            else:
                b.append(nums[i] + b[-1])
        return abs(a[-1] -  b[-1])