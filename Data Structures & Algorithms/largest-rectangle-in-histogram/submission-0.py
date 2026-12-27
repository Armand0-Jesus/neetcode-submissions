# Largest Rectangle in Histogram
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i in range(len(heights) + 1):
            current_height = heights[i] if i < len(heights) else 0

            while stack and heights[stack[-1]] >= current_height:
                height = heights[stack.pop()]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] - 1

                max_area = max(max_area, height * width)

            if i < len(heights):
                stack.append(i)

        return max_area
        