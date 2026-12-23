class Solution(object):
    def intersection(self, nums):
        
        res = []
        freq = {} 

        for i in range(len(nums[0])) :

            freq[nums[0][i]] = freq.get(nums[0][i],0) + 1 
        
        for num in nums[1:] :

            temp = {}

            for ch in num :

                temp[ch] = temp.get(ch,0) + 1 
            
            for ch in freq :

                freq[ch] = min(freq[ch], temp.get(ch,0)) 
        

        for each in freq :

            for _ in range(freq[each]) :
                res.append(each)  
        
        return sorted(res)
