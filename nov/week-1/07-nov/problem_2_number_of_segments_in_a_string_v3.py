class Solution:
    def countSegments(self, s: str) -> int:
        r = 0

        for i in range(len(s)):
            if i == 0 and s[i].isascii() and s[i] != " ":
                r += 1
            elif i != 0 and (s[i - 1] == " " and s[i].isascii() and s[i] != " "):
                r += 1

        return r
