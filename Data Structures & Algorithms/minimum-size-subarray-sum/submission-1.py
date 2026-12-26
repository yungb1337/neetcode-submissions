class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        #we make the window remains valid

        cur_sum = 0
        left = 0
        ans = 10**18
        

        for right in range(len(nums)):

            cur_sum+=nums[right]

            while cur_sum >= target:
                cur_sum-=nums[left]
                ans = min(ans, right-left +1)
                left+=1


        return 0 if ans>10**6 else ans

                
