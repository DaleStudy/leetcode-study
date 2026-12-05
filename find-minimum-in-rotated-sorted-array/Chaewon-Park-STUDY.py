# 찐막 풀이) 이진 탐색
# mid가 회전으로 앞에 온 큰 값 구간에 있으면 오른쪽 절반, 아니면 mid 포함 왼쪽 절반으로 좁힘
# Time: O(log n), Space: O(1)
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            if nums[left] < nums[right]:  # 리뷰 피드백 후 수정 (구간이 이미 정렬돼 있으면 최솟값이 첫번째 원소이므로 즉시 반환)
                return nums[left]
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]

# 풀이2) 투 포인터 방식 - right는 마지막 값에 고정하고 left만 이동
# 마지막 값보다 작아지는 첫 위치 = rotate지점 = 최솟값
# Time: O(n) (아직 O(log n) 조건은 만족 못 함)
# Space: O(1)
# class Solution:
#     def findMin(self, nums: list[int]) -> int:
#         left, right = 0, -1
#         while nums[left] > nums[right]:  # 처음으로 오름차순이 되기 전까지
#             left += 1
#         return nums[left]


# 풀이1) 정렬 후 원래 배열이 될 때까지 rotate
# Time: O(n^2) - 정렬 O(n log n) + 최대 n번 회전, 문제 조건 'You must write an algorithm that runs in O(log n) time.'에 위배
# Space: O(n)
# class Solution:
#     def findMin(self, nums: list[int]) -> int:
#         start = nums[0]
#         nums.sort()
#         trial = 0
#         while nums[0] != start:
#             end = nums.pop()
#             nums.insert(0, end)
#             trial += 1
#             if nums[0] == start and trial != 0:
#                 break
#         return nums[trial]
