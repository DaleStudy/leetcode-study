# TC: O(amount * len(coins))
# SC: O(amount)
# 풀이
#   1. 큰 순서대로 정렬한 후 큰 숫자부터 선택하는 방식 - 재귀적인 풀이가 선택할 수 있는 동전 종류만큼 쌓이기 때문에 비효율적이라고 판단해서 폐기
#   2. 상향식 DP를 사용하여, 인덱스에 있는 amount를 만들 수 있는 최소 동전 개수를 저장하는 방식 시도
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # dp의 index는 amount
        # 예) dp[3]은 3을 만들기 위한 최소 동전 개수
        dp = [0 if i == 0 else -1 for i in range(amount + 1)]

        for x in range(1, amount + 1):
            for coin in coins:
                if coin <= x and dp[x - coin] != -1:
                    if dp[x] == -1:
                        dp[x] = dp[x - coin] + 1
                    else:
                        dp[x] = min(dp[x], dp[x - coin] + 1)

        return dp[amount]

