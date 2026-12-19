class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        l = 0
        mavg = float("-inf")
        summ = 0
        for r in range(len(nums)):
            summ += nums[r]

            if r-l+1 > k:
                summ -= nums[l]
                l+= 1

            if r-l+1 == k:
                mavg = max(mavg, summ/k)

        return mavg
