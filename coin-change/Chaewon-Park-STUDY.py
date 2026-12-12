# 풀이1) 1차원 DP: dp[i] = i원을 만드는 최소 동전 수
# 시간 복잡도: O(금액 × 동전 종류 수), 공간 복잡도: O(금액)
class Solution:
    def coinChange(self, coins, amount):
        dp = [10**10 for _ in range(amount + 1)]
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins: #elem->coin으로 명시적으로 변경
                if coin <= i:  # 지금 동전을 낼 수 있는 경우
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        if dp[-1] == 10**10:
            return -1
        else:
            return dp[-1]
            
