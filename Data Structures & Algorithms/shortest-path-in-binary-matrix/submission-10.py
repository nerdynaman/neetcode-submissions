class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        self.grid = grid
        res = float('inf')

        if grid[0][0] == 1:
            return -1
        queue = deque([(0, 0, 0)])
        self.grid[0][0] = 1


        while queue:
            row, col, length = queue.popleft()

            if row == col == len(grid)-1:
                return length+1

            for i in range(-1, 2):
                for j in range(-1, 2):
                    if self.check(row+i, col+j):
                        self.grid[row+i][col+j] = 1
                        queue.append((row+i, col+j, length+1))

        return -1 

    def check(self, row, col):
        if row>=len(self.grid) or col>=len(self.grid[0]) or row<0 or col<0:
            return False
        if self.grid[row][col] == 1:
            return False
        return True