"""
N: height의 개수

TC: O(N)
SC: O(1)

"""
class Solution:
    def maxArea(self, height: list[int]) -> int:
        i, j = 0, len(height) - 1
        max_area = 0
        while i < j:
            area = min(height[i], height[j]) * (j - i)
            max_area = max(max_area, area)

            # 낮은 높이의 포인터를 이동시켜서 후보 탐색
            if height[i] > height[j]:
                j -= 1
            else:
                i += 1    
        return max_area
