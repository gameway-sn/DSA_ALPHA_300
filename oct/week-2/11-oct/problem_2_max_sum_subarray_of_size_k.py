class Solution:
    def maxSubarraySum(self, arr, k):
        curr_sum = 0
        for i in range(k):
            curr_sum += arr[i]
        max_sum = curr_sum

        for r in range(k, len(arr)):
            curr_sum += arr[r] - arr[r - k]
            max_sum = max(max_sum, curr_sum)

        return max_sum
