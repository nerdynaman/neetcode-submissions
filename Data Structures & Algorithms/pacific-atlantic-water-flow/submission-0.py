class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        self.visited = set()
        self.heights = heights
        
        self.queue = deque()
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if row ==0 or col ==0:
                    self.visited.add((row, col))
                    self.queue.append((row,col))
        self.BFS()

        visited1 = self.visited.copy()
        # print(visited1)
        self.queue = deque()
        self.visited.clear()
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if row ==len(heights)-1 or col ==len(heights[0])-1:
                    self.visited.add((row, col))
                    self.queue.append((row,col))
        self.BFS()

        output = []        
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if (row, col) in visited1 and (row, col) in self.visited:
                    output.append([row, col])

        return output




    
    
    
    def BFS(self):
        # print(self.queue)
        while self.queue:
            row, col = self.queue.popleft()
            currH = self.heights[row][col]

            self.check(row+1,col, currH)
            self.check(row-1,col, currH)
            self.check(row,col+1, currH)
            self.check(row,col-1, currH)

    
    def check(self, row, col, currHeight):
        if row<0 or col<0 or row>=len(self.heights) or col>=len(self.heights[0]) or (row, col) in self.visited or currHeight> self.heights[row][col]:
            return False
        
        self.queue.append((row, col))
        self.visited.add((row, col))
        return True