class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        d = set()
        for x in nums:
            if x not in d:
                d.add(x)
        
        j = 0
        for x in nums:
            if x - 1 not in d:
                cur = x
                i = 1
                while (cur+1) in d:
                    i+=1
                    cur = cur+1
                if j<i:            
                    j = i
                    i = 1

        return j  
        
    

            

            