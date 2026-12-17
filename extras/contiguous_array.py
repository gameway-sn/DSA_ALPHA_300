class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        freq = {0: -1}
        longest = 0
        prefix = 0
        zero = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                prefix += 1
            else:
                zero += 1

            required = prefix - zero

            if required in freq:
                longest = max(longest, i - freq[required])
            else:
                freq[required] = i

        return longest
