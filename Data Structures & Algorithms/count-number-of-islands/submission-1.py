class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.grid = grid
        res = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                ans = self.dfs(row, col)
                print(ans, (row, col))
                res += 1 if ans else 0
        
        return res

    def dfs(self, row, col):

        if self.grid[row][col] == '0':
            return 0
        
        self.grid[row][col] = '0'
        res = 1
        if self.check(row-1, col):
           res += self.dfs(row-1, col)

        if self.check(row+1, col):
            res += 1+self.dfs(row+1, col)

        if self.check(row, col-1):
            res+=  1+self.dfs(row, col-1)

        if self.check(row, col+1):
            res+= 1+self.dfs(row, col+1)

        return res

    
    def check(self, row, col):
        if row<0 or col<0 or row>=len(self.grid) or col>=len(self.grid[0]):
            return False
        return True