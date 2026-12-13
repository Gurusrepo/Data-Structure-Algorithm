class Solution(object):
    def minWindow(self, s, t):
        freq_t = [0] * 128 
        freq_s = [0] * 128 

        left = 0 
        start = 0 
        min_len = float('inf') 

        for i in t :
            freq_t[ord(i)] += 1
        
        for right in range(len(s)):
            freq_s[ord(s[right])] += 1 

            while self.minimum_window(freq_s, freq_t) : 

                window_length = right - left + 1

                if window_length < min_len:
                    min_len = window_length
                    start = left 

                freq_s[ord(s[left])] -= 1
                left += 1 
            
        return "" if min_len == float('inf') else s[start: start+ min_len]
                 
    
    def minimum_window(self,freq_s, freq_t):

        for i in range(128):
            if freq_s[i] < freq_t[i]:
                return False 
        
        return True
