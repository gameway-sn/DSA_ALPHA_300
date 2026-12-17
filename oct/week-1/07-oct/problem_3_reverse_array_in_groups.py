class Solution:
    def reverseInGroups(self, arr, k):
        def reverse(arr, i, j):
            while i < j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

        i = 0
        j = k
        while j < len(arr):
            reverse(arr, i, j - 1)
            i = j
            j += k

        if i < len(arr):
            reverse(arr, i, len(arr) - 1)

        return arr
