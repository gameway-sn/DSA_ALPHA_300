class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        flips_left = k
        longest = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                flips_left -= 1

            while flips_left < 0:
                if nums[left] == 0:
                    flips_left += 1
                left += 1

            longest = max(longest, right - left + 1)

        return longest
