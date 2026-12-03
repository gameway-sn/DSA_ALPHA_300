class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Merge the sorted values into nums1 in place."""
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            n2 = nums2[j]
            if i >= 0 and nums1[i] > n2:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = n2
                j -= 1
            k -= 1
