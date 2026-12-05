class Solution:
    def trap(self, heights: List[int]) -> int:
        
        if len(heights) == 0:
            return 0
        l = [0]*len(heights)
        r = [0]*len(heights)


        w = [0]*len(heights)
        i = 0
        j = len(heights)-1
        ml = heights[0]
        mr = heights[len(heights)-1]
        while(i!=len(heights)):

            if heights[i] > ml:
                ml = heights[i]
            l[i] = ml
            i+=1
            
            if heights[j] > mr:
                mr = heights[j]
            r[j] = mr
            j-=1
        
        for x in range(len(heights)):
            w[x] = max(0, min(l[x],r[x]) - heights[x] )
        
        return sum(w)

            