class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.solution = []
        self.curr = []
        self.nums = nums
        nums.sort()
        self.findSubsets(0)
        return self.solution

    def findSubsets(self, idx):
        if idx >= len(self.nums):
            self.solution.append(self.curr.copy())
            return

        self.curr.append(self.nums[idx])
        self.findSubsets(idx+1)
        self.curr.pop()
        while idx<len(self.nums)-1 and self.nums[idx] == self.nums[idx+1]:
            idx+=1
        self.findSubsets(idx+1)