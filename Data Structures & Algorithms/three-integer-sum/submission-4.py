class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        arr = []
        for x in range(len(nums)):

            elem = nums[x]
            i = x + 1
            r = len(nums)-1

            if (x>0) and nums[x]==nums[x-1]:
                continue
            while(i<r):
                
                if elem + nums[i] + nums[r] == 0:
                    arr.append([elem , nums[i] , nums[r]])
                    i+=1
                    r = r-1
                    while (i<r) and nums[i] == nums[i-1]:
                        i+=1
                    while(i<r) and nums[r] == nums[r+1]:
                        r-=1

                elif elem + nums[i] + nums[r] < 0:
                    i+=1
                else:
                    r-=1
        return arr