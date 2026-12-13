"""
TC: O(N)
SC: O(1)
"""
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        for p in prices[1:]:
            min_price = min(min_price, p)
            max_profit = max(max_profit, p - min_price)
        return max_profit
