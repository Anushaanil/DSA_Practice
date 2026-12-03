import heapq

class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        # heap = []
        # Throws Time limit exceeded as we are generating each and every pair here
        # for num1 in nums1:
        #     for num2 in nums2:
        #         # always keep the val to compare at first
        #         heapq.heappush(heap, [-1 * (num1+num2), (num1, num2)])
        #         while len(heap) > k:
        #             heapq.heappop(heap)
        
        if not nums1 or not nums2 or k <= 0:
            return []
        
        heap = [(nums1[0] + nums2[0], 0, 0)]

        visited = {(0, 0)}
        res = []

        while heap and len(res) < k:

            # 1. Pop smallest element
            _, i, j = heapq.heappop(heap)

            # 2. Add corresponding pair to res
            res.append([nums1[i], nums2[j]])

            # 3. Explore right neighbour (i, j+1)
            if i < len(nums1) and j+1 < len(nums2) and (i, j+1) not in visited:
                heapq.heappush(heap, (nums1[i]+nums2[j+1], i, j+1))
                visited.add((i, j+1))

            # 4. Explore bottom neighbour (i+1, j)
            if i+1 < len(nums1) and j < len(nums2) and (i+1, j) not in visited:
                heapq.heappush(heap, (nums1[i+1]+nums2[j], i+1, j))
                visited.add((i+1, j))

        return res
    
nums1 = [1, 1, 2]
nums2 = [1, 2, 3]
k = 2

s = Solution()
ans = s.kSmallestPairs(nums1, nums2, k)
print(ans)