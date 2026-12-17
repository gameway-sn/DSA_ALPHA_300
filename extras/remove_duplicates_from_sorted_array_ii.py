class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        count = 1
        w = 1

        for r in range(1, len(nums)):
            if nums[r] == nums[r - 1]:
                count += 1
            else:
                count = 1

            if count <= 2:
                nums[w] = nums[r]
                w += 1

        return w
