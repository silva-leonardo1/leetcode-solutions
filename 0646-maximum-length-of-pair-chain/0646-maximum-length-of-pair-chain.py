class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda p: p[1])
        current = float("-inf")
        count= 0 
        for i in range(len(pairs)):
            if pairs[i][0] > current:
                current = pairs[i][1]
                count+=1
        return count