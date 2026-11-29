class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxW = 0
        s, e = 0, len(heights) - 1
        while s < e:
            maxW = max(maxW, min(heights[s], heights[e]) * (e - s))
            if heights[s]  > heights[e]:
                e -= 1
            else:
                s += 1
        return maxW