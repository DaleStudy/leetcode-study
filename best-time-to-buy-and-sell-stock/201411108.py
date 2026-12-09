# TC: O(n), prices의 length만큼 순회
# SC: O(1), profit, min_buy 두 개의 변수만 사용
# 풀이
# 1. min_buy 배열을 생성하여 i일이 되기 전에 팔 수 있는 최소 매수가를 저장, 추가적인 공간 복잡도 필요
# 2. 배열을 사용하지 않고, 변수 하나를 갱신하며 공간 복잡도를 O(1)으로 줄임
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices) == 1:
            return 0
        
        profit = 0
        min_buy = 10001

        for price in prices:
            min_buy = min(min_buy, price)
            profit = max(profit, price - min_buy)
        
        return profit


