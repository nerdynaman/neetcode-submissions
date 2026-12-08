class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        self.adjList = {}
        for u, v in edges:
            if u in self.adjList:
                self.adjList[u].append(v)
            else:
                self.adjList[u] = [v]
            if v in self.adjList:
                self.adjList[v].append(u)
            else:
                self.adjList[v] = [u]

        self.parents = [-1 for i in range(len(self.adjList.keys())+1)]
        self.visited = [False for i in range(len(self.adjList.keys())+1)]

        self.parents[1] = -1
        self.visited[1] = True
        node, root = self.dfs(1)
        print(self.parents, node, root)
        res = set()
        res.add((min(root, node), max(root, node)))
        while True:
            if self.parents[node] != root:
                res.add((min(self.parents[node], node), max(self.parents[node], node)))
                node = self.parents[node]
            else:
                break
        print(res)
        for i in range(len(edges)-1, -1, -1):
            if (edges[i][0], edges[i][1]) in res:
                return edges[i]



    def dfs(self, nodeId):
        for i in self.adjList[nodeId]:
            if self.parents[nodeId] == i:
                continue
            if self.visited[i]:
                return (nodeId, i)
            
            self.visited[i] = True
            self.parents[i] = nodeId
            res = self.dfs(i)
            if res:
                return res

        return False