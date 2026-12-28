class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        if len(prices) < 2:
            return 0
        low = 10**18
        mx = 0
        for price in prices:

            low = min(low,price)

            profit = price-low

            mx = max(mx,profit)
        return mx