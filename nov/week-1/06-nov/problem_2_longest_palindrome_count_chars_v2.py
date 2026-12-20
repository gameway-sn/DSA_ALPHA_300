class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = {}
        for c in s:
            freq[c] = 1 + freq.get(c, 0)

        res = 0
        odd = 0
        for v in freq.values():
            if v % 2 == 0:
                res += v
            else:
                res += (v // 2) * 2
                odd += 1

        if odd:
            res += 1

        return res
