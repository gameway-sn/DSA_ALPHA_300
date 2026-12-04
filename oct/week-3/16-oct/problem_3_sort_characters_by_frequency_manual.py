class Solution:
    def frequencySort(self, s: str) -> str:
        h = {}
        r = []

        for c in s:
            h[c] = 1 + h.get(c, 0)

        print(h)

        # BUG: [[]] * len(s) creates multiple references
        # to the SAME inner list, not independent lists.
        # Appending to one bucket therefore affects all buckets.
        freq = [[]] * len(s)

        # FIX: Create a separate list for every bucket.
        # freq = [[] for _ in range(len(s) + 1)]

        for k, v in h.items():
            freq[v].append(k)

        for i in range(len(freq) - 1, -1, -1):
            if freq[i]:
                for c in freq[i]:
                    r.append(c * i)

        return "".join(r)
