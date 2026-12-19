class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l = 0
        h = num

        while l <= h:
            m = (l + h) // 2
            n = m * m

            if n == num:
                return True
            elif n < num:
                l = m + 1
            else:
                h = m - 1

        return False
