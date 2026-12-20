class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}
        res = []

        for w in strs:
            buckets = [0] * 26
            for c in w:
                buckets[ord(c) - ord("a")] += 1

            signature = tuple(buckets)
            if signature not in freq:
                freq[signature] = []
            freq[signature].append(w)

        for group in freq.values():
            res.append(group)

        return res
