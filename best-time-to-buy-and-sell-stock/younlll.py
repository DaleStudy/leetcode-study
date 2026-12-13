class Solution:
    # Time: O(n) | Space: O(1)
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_price = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                max_price = max(max_price, price - min_price)
        
        return max_price

