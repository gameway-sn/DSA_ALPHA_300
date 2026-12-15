class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        hs = {}

        for i in range(len(nums)):
            if nums[i] in hs and abs(i - hs[nums[i]]) <= k:
                return True

            hs[nums[i]] = i

        return False
