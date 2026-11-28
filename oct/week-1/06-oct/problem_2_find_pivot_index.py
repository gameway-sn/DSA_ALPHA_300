class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        ls = 0
        t = sum(nums)
        rs = -1
        
        for i in range(len(nums)):
            rs = t - ls - nums[i]

            if ls == rs:
                return i
            
            ls += nums[i]


        return -1

