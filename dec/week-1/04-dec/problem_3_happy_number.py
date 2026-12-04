class Solution:
    def isHappy(self, n: int) -> bool:
        def digit_sq(n):
            summ = 0
            while n > 0:
                summ += (n % 10) ** 2
                n //= 10
            return summ

        slow = n
        fast = n

        while True:
            slow = digit_sq(slow)
            fast = digit_sq(digit_sq(fast))

            if slow == 1:
                return True

            if slow == fast:
                return False
