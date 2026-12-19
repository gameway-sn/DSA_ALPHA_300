class Solution:
    def SelectionfrequencySort(self, s: str) -> str:
        freq = {}
        for c in s:
            freq[c] = 1 + freq.get(c, 0)

        chars = list(freq)
        for i in range(len(chars) - 1):
            max_index = i
            for j in range(i + 1, len(chars)):
                if freq[chars[j]] > freq[chars[max_index]]:
                    max_index = j
            chars[i], chars[max_index] = chars[max_index], chars[i]

        return "".join(c * freq[c] for c in chars)
