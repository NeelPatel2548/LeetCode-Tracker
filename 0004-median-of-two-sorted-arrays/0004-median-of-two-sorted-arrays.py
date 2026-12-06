class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A

        m, n = len(A), len(B)
        l, r = 0, m

        while l <= r:
            i = (l + r) // 2
            j = (m + n + 1) // 2 - i

            a = A[i - 1] if i else float("-inf")
            b = A[i] if i < m else float("inf")
            c = B[j - 1] if j else float("-inf")
            d = B[j] if j < n else float("inf")

            if a <= d and c <= b:
                if (m + n) % 2:
                    return max(a, c)
                return (max(a, c) + min(b, d)) / 2

            if a > d:
                r = i - 1
            else:
                l = i + 1
