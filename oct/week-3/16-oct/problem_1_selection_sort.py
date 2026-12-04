class Solution:
    def selectionSort(self, arr):
        for i in range(len(arr)):
            mini = arr[i]
            pos = -1
            for j in range(i + 1, len(arr)):
                if arr[j] < mini:
                    mini = arr[j]
                    pos = j

            if pos != -1:
                temp = arr[i]
                arr[i] = mini
                arr[pos] = temp

        return arr
