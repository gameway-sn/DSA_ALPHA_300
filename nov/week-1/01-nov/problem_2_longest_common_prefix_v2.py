class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs or not strs[0]:
            return ""

        min_length = min(len(word) for word in strs)
        word = strs[0]

        for i in range(min_length):
            for w in strs:
                if word[i] != w[i]:
                    return word[:i]

        return word[:min_length]
