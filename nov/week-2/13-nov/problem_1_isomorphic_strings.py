class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        forward = {}
        reverse = {}

        for a, b in zip(s, t):
            if a in forward and forward[a] != b:
                return False

            if b in reverse and reverse[b] != a:
                return False

            forward[a] = b
            reverse[b] = a

        return True
