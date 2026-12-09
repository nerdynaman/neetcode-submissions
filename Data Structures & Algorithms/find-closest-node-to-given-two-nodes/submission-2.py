class Solution:
    def closestMeetingNode(self, edges: List[int], node1: int, node2: int) -> int:
        self.dist = [-1 for i in edges]
        self.edges = edges

        self.visited = set()
        self.DFS(node1, 0)
        dist1 = self.dist.copy()

        self.dist = [-1 for i in edges]
        self.visited = set()
        self.DFS(node2, 0)
        dist2 = self.dist.copy()

        minDistNode = float('inf')
        minNode = -1
        for i in range(len(self.edges)):
            if dist1[i] == -1 or dist2[i] == -1:
                continue
            
            curr = max(dist1[i], dist2[i])
            if curr<minDistNode:
                minDistNode = curr
                minNode = i

        return minNode
    
    def DFS(self, currNode, level):
        
        curr = 0
        visited = set()
        visited.add(-1)
        while True:
            if currNode in visited:
                return 
            self.dist[currNode] = curr
            curr+=1
            visited.add(currNode)
            currNode = self.edges[currNode]



