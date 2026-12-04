class Solution:
    def sortArrayByParityBubbleSort(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            swapped = False
            for j in range(len(nums) - 1 - i):
                if nums[j] % 2 != 0 and nums[j + 1] % 2 == 0:
                    swapped = True
                    temp = nums[j]
                    nums[j] = nums[j + 1]
                    nums[j + 1] = temp

            if not swapped:
                break

        return nums
