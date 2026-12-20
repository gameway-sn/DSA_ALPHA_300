class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False

        forward = {}
        reverse = {}

        for a, b in zip(pattern, words):
            if a in forward and forward[a] != b:
                return False
            if b in reverse and reverse[b] != a:
                return False

            forward[a] = b
            reverse[b] = a

        return True
