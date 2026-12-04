class Solution:
    def bubbleSort(self, nums):
        while True:
            swapped = False
            for i in range(1, len(nums)):
                if nums[i - 1] > nums[i]:
                    nums[i - 1], nums[i] = nums[i], nums[i - 1]
                    swapped = True

            if not swapped:
                return nums
