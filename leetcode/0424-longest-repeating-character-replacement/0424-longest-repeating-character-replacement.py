class Solution(object):
    def characterReplacement(self, s, k):
        max_freq = 0 
        max_count = 0
        freq = {} 
        left = 0

        for right  in range(len(s)):

            freq[s[right]] = freq.get(s[right],0) + 1 

            max_length = right - left + 1 
            max_freq = max(max_freq, freq[s[right]]) 

            diff = max_length - max_freq  

            if diff > k :
                freq[s[left]] = freq[s[left]] - 1 

                left += 1  # moving left window  
            
            max_count = max(max_count, right-left + 1) 
        
        return max_count
                




        