class Solution(object):
    def shortestBeautifulSubstring(self, s, k):
        l = 0
        c = 0
        ans = ""

        for r in range(len(s)):
            if s[r] == '1':
                c += 1

            while c == k:
                while l <= r and s[l] == '0':
                    l += 1

                curr = s[l:r+1]

                if (not ans or
                    len(curr) < len(ans) or
                    (len(curr) == len(ans) and curr < ans)):
                    ans = curr

                l += 1
                c -= 1

        return ans

