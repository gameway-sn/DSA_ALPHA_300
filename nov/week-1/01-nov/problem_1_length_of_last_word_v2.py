class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        j = len(s) - 1

        while j >= 0:
            if not s[j].isalnum():
                j -= 1
            else:
                break

        r = 0
        i = j

        while i >= 0:
            if s[i].isalnum():
                r += 1
                i -= 1
            else:
                break

        return r
