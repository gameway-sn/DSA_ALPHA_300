class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        # code here
        maxi = -1
        second = -1

        for n in arr:
            if n > maxi:
                second = maxi
                maxi = n
            elif n > second and n != maxi:
                second = n

        return second
