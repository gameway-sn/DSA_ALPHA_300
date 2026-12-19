class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_seen = {}
        for c in s1:
            s1_seen[c] = 1 + s1_seen.get(c, 0)

        seen = {}
        l = 0
        k = len(s1)
        for r in range(len(s2)):
            seen[s2[r]] = 1 + seen.get(s2[r], 0)

            if r - l + 1 > k:
                seen[s2[l]] -= 1
                if seen[s2[l]] == 0:
                    seen.pop(s2[l])
                l += 1

            if r - l + 1 == k and seen == s1_seen:
                return True

        return False
