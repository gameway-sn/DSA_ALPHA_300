class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq = {0: 1}
        count = 0
        prefix = 0

        for i in range(len(nums)):
            prefix += nums[i]
            required = prefix % k

            if required in freq:
                count += freq[required]

            freq[required] = 1 + freq.get(required, 0)

        return count
