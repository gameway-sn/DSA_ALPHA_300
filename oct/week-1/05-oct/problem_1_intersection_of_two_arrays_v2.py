class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s1 = set(nums1)
        s2 = set(nums2)
        r = []
        while s1:
            n = s1.pop()
            if n in s2:
                r.append(n)

        return r

