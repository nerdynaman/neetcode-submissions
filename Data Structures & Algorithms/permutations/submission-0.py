class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.perms = []
        self.nums = nums
        self.sol = []
        self.check()
        return self.sol

    def check(self):
        numsTemp = self.nums

        if len(self.perms) == len(numsTemp):
            self.sol.append(self.perms.copy())
            return
        

        for i in range(len(self.perms), len(numsTemp)):
            self.perms.append(numsTemp[i])

            numsTemp[len(self.perms)-1], numsTemp[i]  = numsTemp[i], numsTemp[len(self.perms)-1]
            self.check()
            numsTemp[i], numsTemp[len(self.perms)-1]  = numsTemp[len(self.perms)-1], numsTemp[i]
            self.perms.pop()
        