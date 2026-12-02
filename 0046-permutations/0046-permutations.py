class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans, path = [], []
        n = len(nums)
        used = [False] * n
        def bt():
            for i in range(n):
                if len(path) == n:
                    ans.append(path.copy())
                    return

                if not used[i]:
                    path.append(nums[i])
                    used[i] = True
                    bt()
                    path.pop()
                    used[i] = False
        bt()
        return ans