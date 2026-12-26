class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        #use two pointers and l will be plus when l+1 > l and r will be minus when r-1 >r
        #bad logic above one
        # to verify breadht [1,2,3,4,5,6]


        ans = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            calc = min(heights[l], heights[r]) * (r-l)
            ans = max(calc,ans)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
            
        return ans
