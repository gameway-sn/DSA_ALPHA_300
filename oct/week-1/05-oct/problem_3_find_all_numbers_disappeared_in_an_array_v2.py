class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        r = []
        for i in range(len(nums)):
            idx = abs(nums[i]) - 1
            nums[idx] = abs(nums[idx]) * -1

        for i, n in enumerate(nums):
            if n > -1:
                r.append(i + 1)

        return r
