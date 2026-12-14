"""
https://leetcode.com/problems/container-with-most-water/ 

시간 복잡도 : O(n)
공간 복잡도 : O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        left, right = 0, len(height) - 1

        while left <= right:
            area = (right - left) * min(height[left], height[right])
            max_area = max(max_area, area)

            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1

        return max_area
