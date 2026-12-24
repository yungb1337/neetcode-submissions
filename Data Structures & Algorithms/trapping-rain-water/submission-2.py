class Solution:
    def trap(self, h: List[int]) -> int:
        
        if len(h) == 0:
            return 0
       
       #using the two pointer approach constant space

        l = 0
        r = len(h) - 1
        calc = 0
        ml = h[l]
        mr = h[r]
        while l < r:
            
            if ml < mr:
                l+=1
                ml = max(ml,h[l])
                calc = calc + ml - h[l]

            
            else:
                r-=1
                mr = max(mr,h[r])
                calc = calc + mr - h[r]
        return calc
        
             