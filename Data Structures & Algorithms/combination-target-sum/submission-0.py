class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.subset = []
        self.nums = nums
        self.solution = []
        self.target = target
        self.backtrack(target, 0)
        return self.solution

    def backtrack(self, remaining, idx):
        if remaining<0 or idx>= len(self.nums) :
            return
        if remaining==0:
            self.solution.append(self.subset.copy())
            return
        
        for i in range(idx, len(self.nums)):
            if self.nums[i]<= remaining:
                self.subset.append(self.nums[i])
                self.backtrack(remaining-self.nums[i], i)
                self.subset.pop()