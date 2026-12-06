class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.nums = candidates
        self.subset = []
        self.solution = []
        self.target = target
        self.backtrack(0, target)
        return self.solution
    
    def backtrack(self, idx, remaining):
        if idx>= len(self.nums) or remaining < 1:
            if remaining==0:
                self.solution.append(self.subset.copy())
            return
        
        self.subset.append(self.nums[idx])
        self.backtrack(idx+1, remaining-self.nums[idx])
        self.subset.pop()
        newIdx = idx
        while newIdx < len(self.nums) -1 and self.nums[newIdx] == self.nums[newIdx+1]:
            newIdx+=1
        self.backtrack(newIdx+1, remaining)