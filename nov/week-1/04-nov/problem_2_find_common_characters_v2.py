class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        final_freq = [float("inf")] * 26

        for w in words:
            temp = [0] * 26
            for c in w:
                temp[ord(c) - ord("a")] += 1

            for i in range(26):
                final_freq[i] = min(final_freq[i], temp[i])

        result = []
        for i in range(26):
            for _ in range(final_freq[i]):
                result.append(chr(i + ord("a")))

        return result
