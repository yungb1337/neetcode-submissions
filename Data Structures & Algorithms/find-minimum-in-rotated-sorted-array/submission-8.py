class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        #the array will always be sorted in two pieces
        #divite the array in two pieces
        #and find the min of both of them

        l = 0 
        r = len(nums) - 1
        ans = 10**18

        while l < r:

            mid = (l+r)//2

            if nums[mid] > nums[r]:
                
                l = mid +1 
            
            else:
                r = mid


        return nums[l]
            

