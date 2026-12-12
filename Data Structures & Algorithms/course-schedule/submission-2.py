class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        self.adjlist = {i:set() for i in range(numCourses)}
        for i, j in prerequisites:
            self.adjlist[j].add(i)
        self.visited = set()

        for i in range(numCourses):
            if i not in self.visited:
                self.current = set()
                if not self.dfs(i):
                    return False

        return True

    def dfs(self, node):
        if node in self.current:
            return False
        if node in self.visited:
            return True

        self.visited.add(node)
        self.current.add(node)
        
        for i in self.adjlist[node]:
            if not self.dfs(i):
                return False
                
        self.current.remove(node)
        return True