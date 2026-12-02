class Solution(object):
    def permute(self, nums):
        
        # time complexity : O(n * n!)
        # space Complexity : O(2N)

        arr = []
        self.backtrack(nums,arr,[False] * len(nums),[]) 
        return arr

    def backtrack(self, nums, arr, used, temp) :

        if len(temp) == len(nums) :
            arr.append(temp[:]) 
            return

        for i in range(len(nums)):

            if not used[i] :
                used[i] = True 
                temp.append(nums[i])
                self.backtrack(nums,arr, used, temp)
                used[i] = False 
                temp.pop()


                