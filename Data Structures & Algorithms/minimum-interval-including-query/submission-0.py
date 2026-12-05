class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        queries = [(j,i) for i, j in enumerate(queries)]
        queries.sort(key= lambda x: x[0])
        intervals.sort(key=lambda x: x[0])

        queriesResult = [0 for _ in queries]

        heap = []
        counter = 0
        for q, index in queries:
            while counter < len(intervals) and intervals[counter][0] <= q:
                siz = intervals[counter][1] - intervals[counter][0] + 1
                heapq.heappush(heap, (siz, intervals[counter]))
                counter+=1
            
            while heap and heap[0][1][1] < q:
                heapq.heappop(heap)
            
            queriesResult[index] = -1 if not heap else heap[0][0]


        
        return queriesResult


