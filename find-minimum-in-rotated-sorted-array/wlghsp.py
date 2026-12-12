"""
TC: O(log N)
SC: O(1)

N: 배열 nums의 원소 개수

- 매 반복마다 탐색 범위를 절반으로 줄이므로 O(log N)
- 별도의 자료구조나 재귀 호출을 사용하지 않으므로 O(1)
"""
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
                
            else:
                right = mid

        return nums[left]

        
