"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        self.nodes = {}
        self.visited = set()

        return self.dfs(node) if node else None


    def dfs(self, node):
        
        currVal = node.val

        if currVal in self.visited:
            return 

        self.visited.add(currVal)
        if node not in self.nodes:
            self.nodes[currVal] = Node(currVal)

        for neighbour in node.neighbors:
            self.dfs(neighbour)
            self.nodes[currVal].neighbors.append(self.nodes[neighbour.val])
        

        return self.nodes[currVal]