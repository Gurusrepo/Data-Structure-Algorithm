import heapq  #for heapification

class Solution(object):
    def topKFrequent(self, words, k):

        words_freq = {}

        for i in words :

            words_freq[i] = words_freq.get(i,0) + 1  
        
        heap = [] 

        for word,freq in words_freq.items() :

            heapq.heappush(heap,(-freq,word)) 
        
       
        res = []
        
        for i in range(k) :
             
             res.append(heapq.heappop(heap)[1])

        return res



        