class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #constraint if one zero no problem but if 2 zeroes and then all the mul will 0

        #prefix sum approach

        #find left prefix array
        lar = [1]*len(nums)
        rar = [1]*len(nums)
        mul1 = 1
        for x in range(len(nums)):
            if x == 0:
                lar[x] = 1
            else:
                lar[x] = mul1*nums[x-1]
                mul1 = lar[x] 
        
        mul1 = 1
        x = len(nums)-1
        while x>=0:
            if x == len(nums)-1:
                rar[x] = 1
                x-=1
            else:
                rar[x] = mul1*nums[x+1]
                mul1 = rar[x]
                x-=1
        arr = [1]*len(nums)
        for x in range(len(nums)):
            arr[x] = lar[x] * rar[x]
        return arr