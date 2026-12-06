class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cur = prices[0]
        pro = 0
        if len(prices) == 0:
            return 0

        for x in prices:

            if x-cur > pro:
                pro = x-cur
            
            if x < cur:
                cur = x
        return pro
