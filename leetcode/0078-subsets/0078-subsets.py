class Solution(object):
    def subsets(self, nums):
        # time Complexity : O(2**n * n) 
        # space Complexity : O(n)

        arr = [] 
        self.backtrack(nums, arr, 0, []) 
        return arr 
    
    def backtrack(self, nums, arr, include, temp):
        arr.append(temp[:]) 

        for i in range(include, len(nums)):

            temp.append(nums[i])
            self.backtrack(nums, arr, i+1, temp) 
            temp.pop()
