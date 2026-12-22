class Solution(object):
    def commonChars(self, words):

        freq = {} 
        res = []

        for i in range(len(words[0])) :
            freq[words[0][i]] = freq.get(words[0][i], 0) + 1 
        
        for word in words[1:] :

            temp = {}
            for i in word :
                temp[i] = temp.get(i,0) + 1 

            
            for ch in freq :
                freq[ch] = min(freq[ch], temp.get(ch, 0))
        
        for ch in freq:
            for _ in range(freq[ch]):
                res.append(ch)

        return res

        