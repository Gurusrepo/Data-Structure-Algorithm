class Solution(object):
    def lengthOfLongestSubstring(self, s):
        max_len = 0
        curr = "" 

        for i in s :

            if i in curr :
               curr =  curr[curr.index(i)+1:]  # omitting first ocur of repeating eg "1R1T7"
            
            curr += i

            max_len = max(len(curr), max_len) 

        return max_len
