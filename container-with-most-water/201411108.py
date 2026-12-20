# TC: O(n), 투 포인터로 height 배열의 길이 내에서 순회
# SC: O(1), left, right, acc만 사용
# 풀이
# - 1. 누적값 계산식 : min(left, right) * right - left / 포인터 이동 조건 : left의 값이 right의 값보다 작으면 left++, 반대는 right--
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = -1

        while left < right:
            left_val = height[left]
            right_val = height[right]
            max_area = max(max_area, min(left_val, right_val) * (right - left))

            if left_val < right_val:
                left += 1
            else:
                right -= 1

        return max_area

