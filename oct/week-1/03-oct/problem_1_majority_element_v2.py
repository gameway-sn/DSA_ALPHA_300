class Solution:
    def findMajority(self, arr):
        # code here

        r = []
        ct1 = 0
        ct2 = 0
        c1 = None
        c2 = None

        for n in arr:
            if n == c1:
                ct1 += 1
            elif n == c2:
                ct2 += 1
            elif ct1 == 0:
                c1 = n
                ct1 = 1
            elif ct2 == 0:
                c2 = n
                ct2 = 1
            else:
                ct1 -= 1
                ct2 -= 1

        f1 = 0
        f2 = 0

        for n in arr:
            if n == c1:
                f1 += 1
            elif n == c2:
                f2 += 1

        n = len(arr)
        if f2 > n // 3:
            r.append(c2)
        if f1 > n // 3:
            r.append(c1)

        return sorted(r)
