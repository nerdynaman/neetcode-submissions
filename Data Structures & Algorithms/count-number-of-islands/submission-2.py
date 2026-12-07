class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.grid = grid
        res = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                ans = self.dfs(row, col)
                res += 1 if ans else 0
        
        return res

    def dfs(self, row, col):

        if row<0 or col<0 or row>=len(self.grid) or col>=len(self.grid[0]) or  self.grid[row][col] == '0' :
            return 0
        
        self.grid[row][col] = '0'
        
        self.dfs(row-1, col) 
        self.dfs(row+1, col) 
        self.dfs(row, col-1) 
        self.dfs(row, col+1)

        return 1