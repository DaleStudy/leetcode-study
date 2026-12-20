# 풀이3) 풀이2 + 이진 탐색 - 시간복잡도를 O(n log n)으로 줄이는 풀이
# end가 항상 오름차순이라 num 이상인 첫 자리를 bisect_left로 찾음
# i == len(end)면 num 이상인 값이 없다는 뜻이라 붙이고, 아니면 교체 (end가 비어 있을 때도 i=0이라 자동으로 붙이기)
# Time: O(n log n), Space: O(n)
from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        end = []
        for num in nums:
            i = bisect_left(end, num)
            if i == len(end):
                end.append(num)
            else:
                end[i] = num #교체
        return len(end)


# 풀이2) end[k] = 길이가 k+1인 증가 수열들 중 가장 작은 끝값
# 같은 길이의 수열들 중에서는 마지막값이 작을수록 최종 수열 길이 길어질 가능성 높아짐
# num(현재 탐색 수)이 end[-1] 크면 이어붙임, 아니면 num 이상인 첫 자리를 num으로 교체

# Time: O(n^2), Space: O(n)
# class Solution:
#     def lengthOfLIS(self, nums: list[int]) -> int:
#         end = []
#         for num in nums:
#             if not end or num > end[-1]:
#                 end.append(num)
#             else:
#                 for i in range(len(end)):
#                     if end[i] >= num:
#                         end[i] = num   
#                         break
#         return len(end)


# 풀이1) DP - dp[i] = i번째 숫자로 끝나는 가장 긴 증가 부분수열 길이
# Time: O(n^2), Space: O(n)

# class Solution:
#     def lengthOfLIS(self, nums: list[int]) -> int:
#         dp=[0 for _ in range(len(nums))]
#         dp[0]=1
#         for i in range(1,len(nums)):
#             max_val=0
#             for j in range(i):
#                 if nums[j]<nums[i]:
#                     max_val=max(max_val,dp[j])
#             dp[i]=max_val+1
#         return max(dp)
