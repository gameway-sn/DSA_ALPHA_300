class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l = 0
        h = len(nums)

        while l < h:
            m = l + (h - l) // 2
            n = nums[m]

            if n == target:
                return m
            elif n < target:
                l = m + 1
            else:
                h = m

        return l
