class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        short_list, long_list = (nums2, nums1) if len(nums2) < len(nums1) else (nums1, nums2)
        total_length = len(nums1) + len(nums2)
        mid = total_length//2

        l, r = 0, len(short_list)

        while l<=r:
            i = (l+r) // 2 # start from mid of short_list
            j = mid - i

            sleft = short_list[i-1] if i>0 else float('-inf')
            sright = short_list[i] if i < len(short_list) else float('inf')

            lleft = long_list[j-1] if j>0 else float('-inf')
            lright = long_list[j] if j < len(long_list) else float('inf')

            if sleft <= lright and lleft <= sright:
                if total_length%2:
                    return float(min(sright, lright))
                return (max(sleft, lleft) + min(sright, lright))/2
            
            elif sleft > lright:
                r = i - 1
            else:
                l = i + 1
