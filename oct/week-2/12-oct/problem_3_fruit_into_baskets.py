class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        seen = {}
        l = 0
        k = 2
        longest = 0

        for r in range(len(fruits)):
            seen[fruits[r]] = 1 + seen.get(fruits[r], 0)

            while len(seen) > k:
                seen[fruits[l]] -= 1
                if seen[fruits[l]] <= 0:
                    seen.pop(fruits[l])
                l += 1

            longest = max(longest, r - l + 1)

        return longest
