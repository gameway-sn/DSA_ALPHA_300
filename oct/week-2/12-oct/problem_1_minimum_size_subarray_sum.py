class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        ml = float("inf")
        t = 0
        l = 0

        for r in range(len(nums)):
            t += nums[r]
            while t >= target:
                ml = min(ml, r - l + 1)
                t -= nums[l]
                l += 1

        if ml == float("inf"):
            return 0
        return ml
