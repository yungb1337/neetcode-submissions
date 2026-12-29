# import math
# class Solution:
#     def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

#         #brute force method
#         mx = max(piles)
        
#         for x in range(1,mx+1):

#             calc = 0

#             for p in piles:
#                 calc = calc + math.ceil(p/x)
#                 if calc > h:
#                     break

#             if calc <= h:
#                 return x


#now apply binary search on this one


import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        #brute force method
        mx = max(piles)
        l = 1
        r = mx
        ans = 10**18
        while l <=r:

            mid = (l+r)//2
            calc = 0
            for p in piles:
                
                calc = calc + math.ceil(p/mid)

                if calc > h:
                    l = mid + 1
                    break
            if calc <= h:
                ans = min(ans,mid)
                r = mid - 1
        return ans

                

















