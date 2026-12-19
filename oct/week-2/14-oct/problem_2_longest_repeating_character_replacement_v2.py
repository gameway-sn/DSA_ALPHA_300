class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_freq = 0
        longest = 0
        seen = {}
        l = 0

        for r, val in enumerate(s):
            seen[val] = 1 + seen.get(val, 0)
            max_freq = max(seen[val], max_freq)

            if (r - l + 1) - max_freq > k:
                seen[s[l]] -= 1
                if seen[s[l]] == 0:
                    seen.pop(s[l])
                l += 1

            longest = max(longest, r - l + 1)

        return longest
