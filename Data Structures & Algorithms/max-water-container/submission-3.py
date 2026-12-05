class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        max_Area = 0

        while l<r:
            area = min(heights[l], heights[r]) * (r-l)
            max_Area = max(area, max_Area)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return max_Area