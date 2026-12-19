class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        l = 0
        seen = set()

        for r in range(0, len(nums)):
            if r - l > k:
                seen.remove(nums[l])
                l += 1

            if nums[r] in seen:
                return True

            seen.add(nums[r])

        return False
