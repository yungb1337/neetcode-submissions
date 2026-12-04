class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        arr = set()

        for x in range(len(nums)):
            prev_seen = set()

            for y in range(x+1,len(nums)):

                target = -(nums[x] + nums[y])

                if target in prev_seen:
                    q = tuple(sorted([nums[x],nums[y],target]))
                    arr.add(q)
                prev_seen.add(nums[y])

        return [list(x) for x in arr]