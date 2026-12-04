class Solution:
    def frequencySort(self, s: str) -> str:
        h = {}
        r = []

        for c in s:
            h[c] = 1 + h.get(c, 0)

        freq = [[] for _ in range(len(s) + 1)]

        for k, v in h.items():
            freq[v].append(k)

        for i in range(len(freq) - 1, 0, -1):
            for c in freq[i]:
                r.append(c * i)

        return "".join(r)
