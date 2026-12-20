class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l, r, s):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return l + 1, r - 1

        left = 0
        right = 0
        longest = 0
        for c in range(len(s)):
            odd = expand(c, c, s)
            even = expand(c, c + 1, s)

            if odd[1] - odd[0] + 1 > longest:
                left = odd[0]
                right = odd[1]
                longest = odd[1] - odd[0] + 1
            if even[1] - even[0] + 1 > longest:
                left = even[0]
                right = even[1]
                longest = even[1] - even[0] + 1

        return s[left:right + 1]
