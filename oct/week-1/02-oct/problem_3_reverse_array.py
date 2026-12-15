class Solution:
    def reverseArray(self, arr):
        # code here

        temp = -1
        j = len(arr) - 1
        i = 0
        while i < j:
            temp = arr[i]
            arr[i] = arr[j]
            arr[j] = temp
            i += 1
            j -= 1

        return arr
