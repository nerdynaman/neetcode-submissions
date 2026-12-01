class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stonesNeg = [-i for i in stones]
        heapq.heapify(stonesNeg)
        while len(stonesNeg)>1:
            i = heapq.heappop(stonesNeg)
            j = heapq.heappop(stonesNeg)

            updatedWeight = max(i, j) - min(i, j)
            if updatedWeight:
                heapq.heappush(stonesNeg, -updatedWeight)
            
        
        return -stonesNeg[0] if stonesNeg else 0