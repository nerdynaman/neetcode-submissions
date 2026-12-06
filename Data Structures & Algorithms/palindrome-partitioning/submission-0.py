class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.chars = [i for i in s]
        self.solution = []
        self.curr = []

        self.findPalindromes(0)
        return self.solution

    def findPalindromes(self, index):

        if index>= len(self.chars):
            self.solution.append(self.curr.copy())
            return
        
        for i in range(index, len(self.chars)):
            currSelection = ''.join(self.chars[index:i+1])
            if self.checkPalindrome(currSelection):
                self.curr.append(currSelection)
                self.findPalindromes(i+1)
                self.curr.pop()
                
    def checkPalindrome(self, s1):
        sizeS1 = len(s1)//2
        i=0
        while i<sizeS1:
            if s1[i] != s1[-1-i]:
                return False
            i+=1
        return True
