class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        self.freshCount = 0
        self.level = 0
        self.grid = grid
        level = []
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                val = grid[row][col]
                if val == 0:
                    continue
                elif val == 1:
                    self.freshCount += 1
                elif val == 2:
                    level.append((row,col))
        
        queue.append(level)
        

        while queue:
            if self.freshCount == 0:
                return self.level

            currLevel = queue.popleft()
            newLevel = []
            self.level += 1

            for row, col in currLevel:
                if self.checkNotRotten(row+1, col):
                    self.grid[row+1][col] = 2
                    newLevel.append((row + 1, col))
                    self.freshCount -= 1
                if self.checkNotRotten(row-1, col):
                    self.grid[row-1][col] = 2
                    newLevel.append((row-1, col))
                    self.freshCount -= 1
                if self.checkNotRotten(row, col-1):
                    self.grid[row][col-1] = 2
                    newLevel.append((row, col-1))
                    self.freshCount -= 1
                if self.checkNotRotten(row, col+1):
                    self.grid[row][col+1] = 2
                    newLevel.append((row, col+1))
                    self.freshCount -= 1
            
            if newLevel:
                queue.append(newLevel)

        return -1


    def checkNotRotten(self, row, col):

        if row<0 or col<0 or row>=len(self.grid) or col>=len(self.grid[0]) or self.grid[row][col]==2 or self.grid[row][col]==0:
            return False
    
        return True