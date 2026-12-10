from contextlib import AsyncExitStack
from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        self.graph = graph
        self.visited = set()
        self.colours = {0: set(), 1: set()}

        for i in range(len(graph)):
            if not self.BFS(i):
                return False

        # for currNode in range(len(graph)):
        #     for adjNode in graph[currNode]:
        #         currNodeColour = 0 if currNode in self.colours[0] else 1
        #         adjColour = (currNodeColour+1)%2

        #         if adjNode not in self.colours[adjColour]:
        #             return False

        return True

    
    
    def BFS(self, node):
        if node in self.visited:
            return True 

        self.queue = deque([(node, 0)])
        self.colours[0].add(node)
        self.visited.add(node)

        while self.queue:
            currNode, currColour = self.queue.popleft()
            newColour = (currColour+1)%2
            for adjNode in self.graph[currNode]:
                if adjNode in self.visited:
                    if adjNode not in self.colours[newColour]:
                        return False
                    continue
                self.visited.add(adjNode)
                self.colours[newColour].add(adjNode)
                self.queue.append((adjNode, newColour))
        
        return True