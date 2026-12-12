class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        self.adjList = {i:set() for i in range(n)}
        self.parents = [-1 for i in range(n)]
        self.visited = set()

        for i,j in edges:
            self.adjList[i].add(j)
            self.adjList[j].add(i)
        
        self.visited.add(0)

        ans = False if not self.dfs(0) else True

        return ans and len(self.visited) == n

    def dfs(self, node):


        for i in self.adjList[node]:
            if i not in self.visited:
                self.visited.add(i)
                self.parents[i] = node
                if not self.dfs(i):
                    return False
            elif i == self.parents[node]:
                continue
            else:
                return False

            
        return True