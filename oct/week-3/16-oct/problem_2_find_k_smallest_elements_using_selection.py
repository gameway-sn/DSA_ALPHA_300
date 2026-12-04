class Solution:
    def selectionSortKElemenet(self, nums, k):
        for i in range(k):
            mini = nums[i]
            pos = -1

            for j in range(i + 1, len(nums)):
                if nums[j] < mini:
                    mini = nums[j]
                    pos = j

            if pos != -1:
                nums[i], nums[pos] = nums[pos], nums[i]

        return nums[:k]
