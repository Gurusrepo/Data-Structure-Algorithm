class Solution(object):
    def isPalindrome(self, x):
        left = 0 
        right = len(str(x))-1 

        while left < right :

            if str(x)[left] != str(x)[right] :
                return False 
            
            left += 1 
            right -= 1 
        
        return True
