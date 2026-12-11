class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        self.prerequisites = prerequisites
        self.adjList = {i: [] for i in range(numCourses)}

        for child, parent in prerequisites:
            self.adjList[parent].append(child)

        self.visited = set()
        self.order = []
        self.active = set()

        for i in range(numCourses):
            if i not in self.visited:
                if not self.DFS(i):
                    return []

        return self.order[::-1]
    
    def DFS(self, node):

        if node in self.active:
            return False
        if node in self.visited:
            return True
        
        self.visited.add(node)

        self.active.add(node)

        for i in self.adjList[node]:
            if not self.DFS(i):
                return False
        
        self.order.append(node)
        self.active.remove(node)
        return True