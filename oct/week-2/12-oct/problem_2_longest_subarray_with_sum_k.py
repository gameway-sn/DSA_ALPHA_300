class Solution:
    def longestSubarray(self, arr, k):
        prefix = 0
        seen = {0: -1}
        longest = 0

        for i in range(len(arr)):
            prefix += arr[i]
            required = prefix - k

            if required in seen:
                longest = max(longest, i - seen[required])

            if prefix not in seen:
                seen[prefix] = i

        return longest
