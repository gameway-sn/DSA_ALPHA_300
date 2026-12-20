class Solution:
    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        r = []
        for w in words:
            if len(w) != len(pattern):
                continue

            forward = {}
            reverse = {}
            status = True
            for a, b in zip(w, pattern):
                if a in forward and forward[a] != b:
                    status = False
                    break
                if b in reverse and reverse[b] != a:
                    status = False
                    break
                forward[a] = b
                reverse[b] = a

            if status:
                r.append(w)

        return r
