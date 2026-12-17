class Solution:
    def firstNonRepeating(self, arr):
        # code here

        hs = {}

        for n in arr:
            hs[n] = 1 + hs.get(n, 0)

        for n in arr:
            if hs[n] == 1:
                return n

        return 0
