# 풀이3) Kadane - 전날과의 가격 차를 이어 더한 구간 합의 최댓값 = 최대 이익 (합이 음수가 되면 rest해서 0부터 시작)
# Time: O(n), Space: O(1)
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        m=len(prices)
        max_val=0
        curr=0
        for i in range(1,m):
            diff=prices[i]-prices[i-1]
            curr=max(0,curr+diff)
            max_val=max(max_val,curr)
        return max_val


# 풀이2) 굳이 dp라는 list를 하나더 copy해서 만들 필요성 없음, 최저가(min_val)와 profit 두 변수만 생성해도 충분!
# Time: O(n), Space: O(1) <공간 복잡도를 줄임>
# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         #문제 풀이 핵심 아이디어
#         # 전역 변수로 profit을 하나 설정하고 max로 갱신, profit=0으로 시작해서 음수가 될 수 없음
#         m=len(prices)
#         min_val=prices[0]
#         profit=0
#         for i in range(1,m):
#             min_val=min(min_val,prices[i])
#             profit=max(profit,prices[i]-min_val)
#         return profit




# # 풀이1) dp
# # Time: O(n), Space: O(n)
# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         #문제 풀이 핵심 아이디어
#         # dp로 접근하되 dp의 각 칸은 i+1번째 날에 파는 경우의 최대 이익을 의미
#         # 그러면 최저가를 어떻게 저장해야 효율적?
#         # 최저가를 min_val 하나로 계속 갱신해서 매번 다시 찾지 않음 (복잡도 최소화)
#         # dp[0]=0이라 max(dp)는 음수가 될 수 없음
#         # 0, 0, 4, 2, 5, 3
#         m=len(prices)
#         dp= prices.copy()
#         dp[0]=0
#         min_val=prices[0]
#         for i in range(1,m):
#             min_val=min(min_val,dp[i])
#             dp[i]-=min_val
#         if max(dp)>0:
#             return max(dp)
#         return 0
