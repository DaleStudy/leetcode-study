# TC: O(n), 리스트의 모든 원소를 방문
# SC: O(1), 추가적인 공간 사용 없음
# 풀이:
#   1. 리스트의 모든 원소를 방문하며 최소값을 찾는다. O(n)으로는 가능하지만, log n으로 풀 수 없음
#   2. log n으로 풀기 위한 방법 찾기 (TODO)
class Solution:
    def findMin(self, nums: list[int]) -> int:
        return min(nums)

