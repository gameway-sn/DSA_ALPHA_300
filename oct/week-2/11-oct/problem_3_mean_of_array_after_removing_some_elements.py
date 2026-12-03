class Solution:
    def trimMean(self, arr: list[int]) -> float:
        arr.sort()
        trim = len(arr) // 20
        end = len(arr) - trim

        total = 0
        for i in range(trim, end):
            total += arr[i]

        return total / (end - trim)
