class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """Move zeros to the end of nums in place."""
        w = 0

        for r in range(len(nums)):
            if nums[r] != 0:
                nums[w] = nums[r]
                w += 1

        while w < len(nums):
            nums[w] = 0
            w += 1
