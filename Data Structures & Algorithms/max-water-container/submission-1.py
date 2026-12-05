class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        #use two pointers and l will be plus when l+1 > l and r will be minus when r-1 >r

        l = 0
        r = len(heights) - 1
        mx = min(heights[l],heights[r]) * (r-l)

        while (l<r):

            if heights[l] > heights[r]:
                r-=1
            elif heights[l] < heights[r]:
                l+=1
            else:
                r-=1
                l+=1
            if mx < (min(heights[l],heights[r]) * (r-l)):
                mx = min(heights[l],heights[r]) * (r-l)

        return mx