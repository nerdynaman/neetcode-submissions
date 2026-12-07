class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.grid = grid
        self.maxArea = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]:
                    res = self.checkArea(row, col)
                    self.maxArea = max(self.maxArea, res)

        return self.maxArea


    def checkArea(self, row, col):

        if row<0 or col<0 or row>= len(self.grid) or col>= len(self.grid[0]) or self.grid[row][col] == 0:
            return 0
    
        self.grid[row][col] = 0
        res = 0
        res += self.checkArea(row, col-1)
        res += self.checkArea(row, col+1)
        res += self.checkArea(row+1, col)
        res += self.checkArea(row-1, col)

        return 1 + res