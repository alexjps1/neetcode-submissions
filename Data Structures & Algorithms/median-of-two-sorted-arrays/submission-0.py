class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # say nums1 is longer and holds the whole first half at first
        n = len(nums1)
        m = len(nums2)
        if m > n:
            n, m = m, n
            nums1, nums2 = nums2, nums1
        
        odd = (n + m) % 2 > 0
        i = (n + m - 1) // 2 + 1
        j = 0

        L1 = nums1[i-1] if i > 0 else float('-inf')
        R1 = nums1[i]   if i < n else float('inf')
        L2 = nums2[j-1] if j > 0 else float('-inf')
        R2 = nums2[j]   if j < m else float('inf')

        while i > 0 and L1 > R2:
            i -= 1
            j += 1
            L1 = nums1[i-1] if i > 0 else float('-inf')
            R1 = nums1[i]   if i < n else float('inf')
            L2 = nums2[j-1] if j > 0 else float('-inf')
            R2 = nums2[j]   if j < m else float('inf')
        
        if odd:
            return max(L1, L2)

        # even case get max of left and min of right
        maxleft = max(L1, L2)
        minright = min(R1, R2)
        return (maxleft + minright) / 2

