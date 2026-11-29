class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #constraint if one zero no problem but if 2 zeroes and then all the mul will 0

        count_zero=0
        mul = 1
        indx = 0
        arr = [0]*len(nums)
        for x in range(len(nums)):
            if nums[x]==0:
                count_zero += 1
                if count_zero>1:
                    break
                indx = x

            else:
                mul = mul*nums[x]    
        
        if count_zero > 1:
            return [0]*len(nums)
        if count_zero ==1:
            arr = [0]*len(nums)
            arr[indx] = mul
            return arr

        for x in range(len(nums)):
            arr[x] = int(mul/nums[x])
        return arr
