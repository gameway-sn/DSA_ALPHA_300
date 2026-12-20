class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        r = []
        last = float("-inf")

        for i in range(len(s)):
            if s[i] == c:
                last = max(last, i)
            r.append(abs(last - i))

        last = float("inf")
        for i in range(len(s) - 1, -1, -1):
            if s[i] == c:
                last = min(last, i)
            r[i] = min(r[i], abs(i - last))

        return r
