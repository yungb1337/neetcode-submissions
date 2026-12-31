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
                s = 0
                cur = x
                while cur+s in f:
                    s+=1
                ans = max(ans,s)
        return ans



            

            