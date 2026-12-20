# 풀이1) 투포인터 기법
# 낮은 쪽을 옮기는 이유: 물 높이는 낮은 막대가 정하기 때문
# Time: O(n), Space: O(1) - n: height 길이
class Solution:
    def maxArea(self, height: list[int]) -> int:
        h = len(height)
        left, right = 0, h - 1
        max_area = 0
        while left < right:
            width = right - left
            min_height = min(height[left], height[right])
            max_area = max(max_area, width * min_height)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
        
