class Solution:
    def trimMean(self, arr: list[int]) -> float:
        arr.sort()

        n = int(len(arr) * 0.05)
        summ = 0
        for i in range(n, len(arr) - n):
            summ += arr[i]

        return summ / int(len(arr) - (2 * n))
