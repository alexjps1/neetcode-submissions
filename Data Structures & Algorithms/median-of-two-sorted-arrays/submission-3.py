class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # say nums1 is shorter and we search over it
        n = len(nums1)
        m = len(nums2)
        if m < n:
            n, m = m, n
            nums1, nums2 = nums2, nums1

        odd = (n + m) % 2 > 0 
        half = (n + m + 1) // 2
        # plus one rounds division up so left side gets extra element on left side
        # this matches "in the odd case, left half (L1 or L2) includes the median spot"
        
        # range of values that i can take on in the smaller array
        l = 0
        r = n
        while l <= r:
            mid = (l + r) // 2
            i = mid
            j =  half - i
            L1 = nums1[i-1] if i > 0 else float('-inf')
            R1 = nums1[i]   if i < n else float('inf')
            L2 = nums2[j-1] if j > 0 else float('-inf')
            R2 = nums2[j]   if j < m else float('inf')
            if L1 > R2:
                r = mid - 1
            elif L2 > R1:
                l = mid + 1
            else:
                # valid partition
                if odd:
                    return max(L1, L2)
                else:
                    maxleft = max(L1, L2)
                    minright = min(R1, R2)
                    return (maxleft + minright) / 2

