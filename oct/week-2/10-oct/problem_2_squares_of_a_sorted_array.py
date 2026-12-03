class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        i = 0
        j = len(nums) - 1
        k = j
        r = [0] * len(nums)

        while i <= j:
            n1 = abs(nums[i]) * abs(nums[i])
            n2 = abs(nums[j]) * abs(nums[j])

            if n1 < n2:
                r[k] = n2
                j -= 1
            else:
                r[k] = n1
                i += 1
            k -= 1

        return r
