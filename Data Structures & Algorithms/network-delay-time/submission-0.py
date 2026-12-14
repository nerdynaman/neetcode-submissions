class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        self.adjList = {i: set() for i in range(1,n+1)}
        
        for source, dest, w in times:
            self.adjList[source].add((dest, w))

        self.heap = []

        heapq.heappush(self.heap, (0, k))

        self.dist = [float('inf') for _ in range(n+1)]

        self.dist[k] = 0

        print(self.adjList)
        while self.heap:
            print(self.heap)
            currDist, currNode = heapq.heappop(self.heap)

            for eachAdjNode, weight in self.adjList[currNode]:

                newDist = currDist + weight

                if newDist < self.dist[eachAdjNode]:
                    self.dist[eachAdjNode] = newDist
                    heapq.heappush(self.heap, (newDist, eachAdjNode))

        print(self.dist)
        return -1 if max(self.dist[1:]) == float('inf') else max(self.dist[1:])