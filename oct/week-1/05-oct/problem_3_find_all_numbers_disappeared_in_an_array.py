class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            cur = abs(nums[i]) - 1

            if nums[cur] > 0:
                nums[cur] *= -1

        r = []
        
        for i in range(len(nums)):
            if nums[i] > 0:
                r.append(i+1)


        return r

