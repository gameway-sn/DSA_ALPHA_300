class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        r = 0

        for i, n in enumerate(nums):
            r ^= (i + 1) ^ n

        return r
