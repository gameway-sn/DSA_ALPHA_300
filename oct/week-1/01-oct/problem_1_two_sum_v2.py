class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hs = {}

        for i in range(len(nums)):
            comp = target - nums[i]

            if comp in hs:
                return [hs[comp], i]

            hs[nums[i]] = i
