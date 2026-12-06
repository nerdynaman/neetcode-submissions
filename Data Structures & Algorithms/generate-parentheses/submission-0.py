class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        self.solution = []

        self.create('', n, 0, 0)

        return self.solution

    def create(self, currSolution, remainingN, opened, closed):
        if remainingN <1 :
            self.solution.append(currSolution + (opened-closed)*')')
            return

        self.create(currSolution + '(', remainingN-1, opened+1, closed)
        if opened>closed:
            self.create(currSolution + ')', remainingN, opened, closed+1)
