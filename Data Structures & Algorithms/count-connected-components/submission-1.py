class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.edges = edges
        self.visited = set()
        count = 0

        self.adjList = {i:set() for i in range(n)}
        for i,j in edges:
            self.adjList[i].add(j)
            self.adjList[j].add(i)

        for i in self.adjList:
            if i not in self.visited:
                count += 1
                self.DFS(i)

        return count

    
    def DFS(self, node):
        # if node in self.visited:
        #     return
        
        self.visited.add(node)
        
        for i in self.adjList[node]:
            if i not in self.visited:
                self.DFS(i)



