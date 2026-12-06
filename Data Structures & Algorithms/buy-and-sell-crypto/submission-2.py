class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 0:
            return 0
        cur = prices[0]
        pro = 0
        

        for x in prices:

            if x-cur > pro:
                pro = x-cur
            
            if x < cur:
                cur = x
        return pro
