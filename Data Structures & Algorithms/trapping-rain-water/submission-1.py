class Solution:
    def trap(self, heights: List[int]) -> int:
        
        if len(heights) == 0:
            return 0
        l = [0]*len(heights)
        r = [0]*len(heights)

        i = 0
        j = len(heights)-1
        calc = 0

        ml = heights[0]
        mr = heights[j]
    
        for x in range(len(heights)):

            if heights[x] > ml:
                ml = heights[x]
            
            l[x] = ml

            if heights[j] > mr:
                mr = heights[j]
            r[j] = mr
            j-=1
                
        for y in range(len(heights)):

            calc = calc + max(0, min(r[y],l[y]) - heights[y] )
        return calc
            