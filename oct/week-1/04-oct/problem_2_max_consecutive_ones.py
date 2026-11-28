class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        m=0
        c = 0

        for n in nums:
            if n == 1:
                c+=1
                m = max(m, c)
            else:
                c=0

        return m

