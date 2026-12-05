# TC: O(log n), 이진 탐색을 사용하여 중앙값과 마지막 값을 비교하여 최소값을 찾는다.
# SC: O(1), 추가적인 공간 사용 없음
# 풀이:
#   1. 리스트의 모든 원소를 방문하며 최소값을 찾는다. O(n)으로는 가능하지만, log n으로 풀 수 없음
#   2. 이진 탐색을 활용하여 시간 복잡도를 log n으로 줄인다.
#   3. 별도로 배열에 공간을 할당하지 않고, 투 포인터를 통해서 최소값을 찾는다. 이전 풀이들의 공간 복잡도는 O(1)이 아니라 O(n)이고, 이 풀이가 진짜 O(1)이다.

import math

class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = math.floor(left + (right - left) / 2)
            
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]

