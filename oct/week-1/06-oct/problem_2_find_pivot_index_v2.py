class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix = 0
        total = sum(nums)
        for i in range(len(nums)):
            required = total - prefix - nums[i]

            if prefix == required:
                return i

            prefix += nums[i]

        return -1
