class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        k = len(p)
        l = 0
        rs = []

        need = [0] * 26
        w = [0] * 26
        for c in p:
            need[ord(c) - ord("a")] += 1

        for r in range(len(s)):
            w[ord(s[r]) - ord("a")] += 1
            if r - l + 1 > k:
                w[ord(s[l]) - ord("a")] -= 1
                l += 1

            if r - l + 1 == k and w == need:
                rs.append(l)

        return rs
