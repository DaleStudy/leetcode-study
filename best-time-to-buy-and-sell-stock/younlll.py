class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minPrice = prices[0]
        maxPrice = 0

        for price in prices:
            if price < minPrice:
                minPrice = price
            else:
                maxPrice = max(maxPrice, price - minPrice)
        
        return maxPrice

