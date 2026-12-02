class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = 0

        for j in range(len(nums)):
            # Your mistake: Accessing nums[i] before checking
            # whether i is within bounds can cause IndexError.
            # Also, the while loop and repeated checks are unnecessary.

            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
