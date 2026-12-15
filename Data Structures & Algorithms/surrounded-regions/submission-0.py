class Solution:
    def solve(self, board: List[List[str]]) -> None:
        self.board =board
        self.visited = set()

        for i in range(len(self.board)):
            for j in range(len(self.board[0])):
                if i==0 or j==0 or i== len(self.board)-1 or j== len(self.board[0])-1:
                    self.DFS(i, j)

        print(self.visited)

        for i in range(len(self.board)):
            for j in range(len(self.board[0])):
                if (i,j) not in self.visited and self.board[i][j] == 'O':
                    self.board[i][j] = 'X'

    def DFS(self, x, y):
        if x<0 or y<0 or x>=len(self.board) or y>= len(self.board[0]) or self.board[x][y] == 'X' or (x,y) in self.visited:
            return False

        self.visited.add((x, y))
        
        self.DFS(x+1,y)
        self.DFS(x-1,y)
        self.DFS(x, y+1)
        self.DFS(x, y-1)
