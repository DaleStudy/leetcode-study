"""
N: nums의 원소 개수

TC: O(N^2)
- O(N): dp 초기화
- O(N^2): 이중 반복문을 통한 상태 전이
- O(N): max(dp)

SC: O(N)
- dp 배열
"""
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)

        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
