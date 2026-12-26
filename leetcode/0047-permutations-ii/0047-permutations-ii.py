class Solution(object):
    def permuteUnique(self, nums):

        res = set()

        self.backtrack(nums, res, 0) 

        return list(res)
        

    def backtrack(self, nums, res, index):

        if index == len(nums):
            res.add(tuple(nums[:])) 
            return
        
        for i in range(index,len(nums)):

            nums[i], nums[index] = nums[index], nums[i] 

            self.backtrack(nums, res, index+1)

            nums[i], nums[index] = nums[index], nums[i] 
        
        