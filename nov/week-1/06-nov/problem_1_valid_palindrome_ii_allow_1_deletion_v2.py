class Solution:
    def validPalindrome(self, s: str) -> bool:
        def pal(s, i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        i = 0
        j = len(s) - 1

        while i < j:
            if s[i] != s[j]:
                left = pal(s, i + 1, j)
                right = pal(s, i, j - 1)
                return left or right

            i += 1
            j -= 1

        return True
