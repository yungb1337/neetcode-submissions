class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) ==1:
            return 1
        f = set(nums)
        s = 0
        ans = 0
        for x in f:

            if x - 1 not in f:
                s = 1
                cur = x
                while cur+1 in f:
                    s+=1
                    cur+=1
                ans = max(ans,s)
                s = 0
        return ans



            

            