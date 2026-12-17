class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s = set(nums1)
        s2 = set(nums2)
        r = []
        for n in s2:
            if n in s:
                r.append(n)

        return r
