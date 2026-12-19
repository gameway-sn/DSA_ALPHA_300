class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        h = x

        while l <= h:
            m = (l + h) // 2
            n = m * m

            if n == x:
                return m
            elif n < x:
                l = m + 1
            else:
                h = m - 1

        return h
