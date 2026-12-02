class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans, path = [], []
        s = 0

        def backtrack(start):
            nonlocal s
            if s > target:
                return
                
            for i in range(start, len(candidates)):
                if s == target:
                    ans.append(path.copy())
                    return
                
                path.append(candidates[i])
                s += candidates[i]
                backtrack(i)
                path.pop()
                s -= candidates[i]
        backtrack(0)
        return ans
