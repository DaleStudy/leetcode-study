"""
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

시간 복잡도 : O(n)
공간 복잡도 : 
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):
            max_profit = max(max_profit, prices[i] - min_price)
            min_price = min(min_price, prices[i])

        return max_profit
