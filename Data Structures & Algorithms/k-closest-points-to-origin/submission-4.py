class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i in range(k):
            dist = self.getDist(points[i])
            heap.append((-dist, points[i]))
        heapq.heapify(heap)

        for i in range(k, len(points)):
            dist = self.getDist(points[i])
            if dist < -heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, (-dist, points[i]))
        
        result = [i[1] for i in heap]
        return result
                

    
    def getDist(self, coord1):

        return ((coord1[0])**2 + (coord1[1])**2)**0.5