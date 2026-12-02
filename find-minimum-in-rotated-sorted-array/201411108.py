# TC: O(log n), 이진 탐색을 사용하여 중앙값과 마지막 값을 비교하여 최소값을 찾는다.
# SC: O(1), 추가적인 공간 사용 없음
# 풀이:
#   1. 리스트의 모든 원소를 방문하며 최소값을 찾는다. O(n)으로는 가능하지만, log n으로 풀 수 없음
#   2. 이진 탐색을 활용하여 시간 복잡도를 log n으로 줄인다.

import math

class Solution:
    def findMin(self, nums: list[int]) -> int:
        target_nums = nums[:]

        while True:
            if len(target_nums) == 2:
                if target_nums[0] > target_nums[1]:
                    return target_nums[1]
                return target_nums[0]
            if len(target_nums) <= 1:
                return target_nums[0]
            
            middle_index = math.floor(len(target_nums) / 2)
            middle_value = target_nums[middle_index]
            last_value = target_nums[-1]

            if middle_value > last_value:
                target_nums = target_nums[middle_index:]
            else:
                target_nums = target_nums[:middle_index + 1]

