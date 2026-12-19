class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        longest = 0
        ones = 0
        zeros = 0
        l = 0

        for r, val in enumerate(nums):
            if val == 1:
                ones += 1
            else:
                zeros += 1

            while zeros > k:
                if nums[l] == 1:
                    ones -= 1
                else:
                    zeros -= 1
                l += 1

            longest = max(longest, r - l + 1)

        return longest
