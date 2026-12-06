class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        self.n = n
        self.solution = []
        self.curr = []
        self.isValidC = [[None for _ in range(n)] for _ in range(n)]
        self.check(0)
        return self.solution

    def check(self, rowIdx):
        if rowIdx == self.n:
            self.solution.append(self.curr.copy())
            return 

        for col in range(self.n):
            if self.isValidC[rowIdx][col] == None:
                res = self.validColumn(rowIdx, col)
                self.isValidC[rowIdx][col] = res
            else:
                res = self.isValidC[rowIdx][col]
            if res:
                self.curr.append(self.getString(col))
                self.check(rowIdx+1)
                self.curr.pop()
        
        self.isValidC[rowIdx] = [None for _ in range(self.n)]

    def getString(self, col):
        return '.' * col + 'Q' + '.' * (self.n-col-1)

    def validColumn(self, row, col):
        for i in range(row):
            if self.curr[i][col] == 'Q':
                return False

        tmpRow, tmpCol = row, col
        while row>=1 and col >= 1:
            if self.curr[row-1][col-1] == 'Q':
                return False
            row -= 1
            col -=1
        
        row, col = tmpRow, tmpCol
        while row>=1 and col < self.n-1:
            if self.curr[row-1][col+1] == 'Q':
                return False
            row -= 1
            col +=1
        
        return True