import heapq
class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        # solve directly using min heap
        heap = [[nums1[0]+nums2[0], 0, 0]]
        visited = {(0, 0)}
        res = []

        while heap and len(res) < k:
            _, i, j = heapq.heappop(heap)
            res.append([nums1[i], nums2[j]])

            # rightside
            if i < len(nums1) and j+1 < len(nums2) and (i, j+1) not in visited:
                heapq.heappush(heap, [nums1[i]+nums2[j+1], i, j+1])
                visited.add((i, j+1))
            
            # downside
            if i+1 < len(nums1) and j < len(nums2) and (i+1, j) not in visited:
                heapq.heappush(heap, [nums1[i+1]+nums2[j], i+1, j])
                visited.add((i+1, j))
        
        return res