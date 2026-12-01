class MedianFinder:

    def __init__(self):
        self.firstHeap = []
        self.secondHeap = []
        

    def addNum(self, num: int) -> None:
        if self.secondHeap and self.firstHeap :
            if num > -self.firstHeap[0]:
                heapq.heappush(self.secondHeap, num)
            else:
                heapq.heappush(self.firstHeap, -num)
        elif self.firstHeap:
            if num < -self.firstHeap[0]:
                heapq.heappush(self.firstHeap, -num)
            else:
                heapq.heappush(self.secondHeap, num)
        else:
            heapq.heappush(self.firstHeap, -num)

        if abs(len(self.firstHeap) - len(self.secondHeap)) > 1:
            if len(self.firstHeap)>len(self.secondHeap):
                heapq.heappush(self.secondHeap,-heapq.heappop(self.firstHeap))
            else:
                heapq.heappush(self.firstHeap,-heapq.heappop(self.secondHeap))



    def findMedian(self) -> float:
        if (len(self.firstHeap)+len(self.secondHeap))%2 == 0:
            return (-self.firstHeap[0]+self.secondHeap[0])/2
        elif len(self.firstHeap) > len(self.secondHeap):
            return -self.firstHeap[0]
        else:
            return self.secondHeap[0]


