class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.visited = [set() for _ in range(len(board))]
        self.board = board
        self.word = word

        for row in range(len(board)):
            for col in range(len(board[0])):
                # if col in self.visited[row]:
                #     continue
                self.curr = set()
                if self.checkWord(0, row, col):
                    return True

        return False


    def checkWord(self, idx, row, col):
        if row >= len(self.board) or col >= len(self.board[0]) or row<0 or col<0:
            return False

        self.visited[row].add(col)
        
        if self.word[idx] != self.board[row][col]:
            return False
        
        boxNum = (row)*len(self.board[0])+col
        if boxNum in self.curr:
            return False
        self.curr.add(boxNum)

        if idx == len(self.word) -1 :
            return True

        result = (
            self.checkWord(idx+1, row, col+1) or
            self.checkWord(idx+1, row, col-1) or
            self.checkWord(idx+1, row+1, col) or
            self.checkWord(idx+1, row-1, col) )

        self.curr.remove(boxNum)

        return result