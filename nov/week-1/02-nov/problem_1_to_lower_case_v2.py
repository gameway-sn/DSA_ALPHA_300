class Solution:
    def toLowerCase(self, s: str) -> str:
        r = []

        for c in s:
            if c.isupper():
                r.append(chr(ord(c) + 32))
            else:
                r.append(c)

        return "".join(r)
