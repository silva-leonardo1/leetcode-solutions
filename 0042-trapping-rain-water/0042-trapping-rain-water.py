class Solution:
    def trap(self, height: list[int]) -> int:
        water = 0
        stack = []

        for i in range(len(height)):
            
            while stack and height[stack[-1]] <= height[i]:
                right = height[i]
                mid = stack.pop()
                if not stack:
                    break
                left = stack[-1]
                water_level = min(height[left], right) - height[mid]
                water += ((i - left) - 1) * water_level
            stack.append(i)
        return water