class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        self.digitsMap = {'2':'abc', '3':'def', '4':'ghi', '5':'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}
        self.solutions = []
        self.digits = digits
        self.curr = []
        if not digits:
            return []
        self.perms(0)
        return self.solutions

    def perms(self, idx):
        if idx >= len(self.digits):
            self.solutions.append(''.join(self.curr))
            return

        for i in self.digitsMap[self.digits[idx]]:
            self.curr.append(i)
            self.perms(idx+1)
            self.curr.pop()
