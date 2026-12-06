class Solution:
    solution = []
    nums = []
    subset = []
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.nums = nums
        self.subset = []
        self.solution = []
        self.backtrack(0)
        return self.solution
        
    def backtrack(self, idx):
        if idx >= len(self.nums):
            self.solution.append(self.subset.copy())
            return

        self.subset.append(self.nums[idx])
        self.backtrack(idx+1)
        self.subset.pop()
        self.backtrack(idx+1)