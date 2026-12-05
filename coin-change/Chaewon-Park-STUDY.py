# 풀이1) dp[i] = i원을 만드는 minimum 동전 갯수 
# Time: O(금액 × 동전 종류 수), Space: O(금액)

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp=[10**10 for _ in range(amount+1)] #만들 수 없는 금액은 의도적으로 큰 값으로 두기 
        dp[0]=0 #0원은 0
        for i in range(1, amount + 1):   
            for elem in coins:
                if elem<=i: #현재 선택한 elem동전을 낼 수 있는 경우 
                    dp[i]=min(dp[i],dp[i-elem]+1)
        if dp[-1]==10**10: #불가능
            return -1
        else:
            return dp[-1]
            
