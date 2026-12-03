import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # heap = nums
        # heapq.heapify(heap)
        heap = []

        for num in nums:
            heapq.heappush(heap, num)
            
            if len(heap) > k:
                heapq.heappop(heap)
            
        return heap[0]