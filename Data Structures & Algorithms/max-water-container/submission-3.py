class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        #use two pointers and l will be plus when l+1 > l and r will be minus when r-1 >r

        area = 0

        l = 0
        r = len(heights)-1

        while l <=r:
            ml = min(heights[l],heights[r]) * (r-l)
            area = max(area,ml )

            if heights[l] > heights[r]:
                r-=1
            
            else:
                l+=1
        return area