class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        need = [0] * 26
        w = [0] * 26

        for c in s1:
            need[ord(c) - ord("a")] += 1

        l = 0
        for r in range(len(s2)):
            w[ord(s2[r]) - ord("a")] += 1

            if r - l + 1 > k:
                w[ord(s2[l]) - ord("a")] -= 1
                l += 1

            if r - l + 1 == k and need == w:
                return True

        return False
