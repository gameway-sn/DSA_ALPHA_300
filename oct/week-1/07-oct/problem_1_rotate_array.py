class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """Rotate nums in place to the right by k steps."""
        def reverse(nums, left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        n = len(nums)
        if n > 0:
            k %= n
            reverse(nums, 0, n - 1)
            reverse(nums, 0, k - 1)
            reverse(nums, k, n - 1)
