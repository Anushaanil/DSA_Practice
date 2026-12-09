import heapq
class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        

    def addNum(self, num: int) -> None:
        if not self.maxheap:
            heapq.heappush(self.maxheap, -1*num)

        elif num <= -1*self.maxheap[0]:
            heapq.heappush(self.maxheap, -1*num)

        else:
            heapq.heappush(self.minheap, num)

        while len(self.maxheap) > 1 + len(self.minheap):
            heapq.heappush(self.minheap, -1*heapq.heappop(self.maxheap))

        while len(self.minheap) > 1 + len(self.maxheap):
            heapq.heappush(self.maxheap, -1*heapq.heappop(self.minheap))
        

    def findMedian(self) -> float:
        if not self.maxheap and not self.minheap:
            return 0.0

        elif len(self.maxheap) - len(self.minheap) == 1:
            return float(-1 * self.maxheap[0])

        elif len(self.minheap) - len(self.maxheap) == 1:
            return float(self.minheap[0])

        else:
            return (self.minheap[0] + (-1 * self.maxheap[0]))/2
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()