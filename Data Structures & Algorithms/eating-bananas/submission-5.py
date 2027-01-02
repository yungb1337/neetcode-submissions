class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        mx = max(piles)

        l = 1
        r = mx
        ans = 10**18
        while l <= r:

            mid = (l+r) // 2
            scr = 0
            for p in piles:
                import math
                scr = scr + math.ceil(p/mid)
                if scr > h:
                    break
            
            if scr > h:
                l = mid + 1
            
            else:
                ans = min(ans,mid)
                r = mid - 1
        return ans
            
