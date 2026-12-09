"""
- Max heap: The largest element among the elements stored in it is at the root.
- Min heap: The smallest element among the elements stored in it is at the root.
Lower half — smaller numbers
3
Example elements: [1, 2, 3]

The root (3) is the largest element of the lower half.


Min Heap
Upper half — larger numbers
4
Example elements: [4, 5, 6]

The root (4) is the smallest element of the upper half.


Median
\[
\frac{3+4}{2}=3.5
\]
"""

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

        print(self.minheap)
        print(self.maxheap)
        print('\n')
        

    def findMedian(self) -> float:
        if not self.maxheap and not self.minheap:
            return 0.0
        
        elif len(self.maxheap) - len(self.minheap) ==1:
            return float(-1 * self.maxheap[0])
        
        elif len(self.minheap) - len(self.maxheap) ==1:
            return float(self.minheap[0])
        
        return (self.minheap[0] + -1*(self.maxheap[0]))/2
        


# Your MedianFinder object will be instantiated and called as such:
medianFinder = MedianFinder()
print(medianFinder.findMedian())
medianFinder.addNum(2)    # arr = [1]
medianFinder.addNum(3)    # arr = [1, 2]
# print(medianFinder.findMedian())  # return 1.5 (i.e., (1 + 2) / 2)
medianFinder.addNum(4)     # arr[1, 2, 3]
medianFinder.addNum(5)
print(medianFinder.findMedian())  # return 2.0