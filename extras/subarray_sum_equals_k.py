class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        freq = {0: 1}
        prefix = 0
        count = 0

        for i in range(len(nums)):
            prefix += nums[i]
            required = prefix - k

            if required in freq:
                count += freq[required]

            freq[prefix] = 1 + freq.get(prefix, 0)

        return count
