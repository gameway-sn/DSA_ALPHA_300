class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = x
        rev = 0
        while num > 0:
            digit = num % 10
            num //= 10
            rev = rev * 10 + digit

        return rev == x
