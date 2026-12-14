class Solution(object):
    def findAnagrams(self, s, p):
        freq_p = {}
        freq_s = {} 

        res = []

        left = 0
        right = 0 

        if len(s) < len(p):
            return []
        

        for ch in p :
            freq_p[ch] = freq_p.get(ch,0) + 1 

        while right < len(p):
            freq_s[s[right]] = freq_s.get(s[right],0) + 1 
            right += 1
        
        while True :

            if self.findValidAnagram(freq_s, freq_p):
                res.append(left) 
            

            freq_s[s[left]] -= 1 

            # remove unwanted elements 
            if freq_s[s[left]] == 0 :
                del freq_s[s[left]]

            left += 1 

             # cache
            if right == len(s):
                break

            freq_s[s[right]] = freq_s.get(s[right],0) + 1

            right += 1 

             
        return res

            

    def findValidAnagram(self, freq_s, freq_p): 

        if freq_s != freq_p :
            return False
        
        return True
        