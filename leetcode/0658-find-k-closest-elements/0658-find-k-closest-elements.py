import heapq

class Solution(object):
    def findClosestElements(self, arr, k, x):
        heap = []

        for nums in arr :
            heapq.heappush(heap, (-abs(nums-x),-nums,nums)) 
        
            if len(heap) > k :
                heapq.heappop(heap) 
        
        print(heap) 

        return sorted([each[2] for each in heap])

    
        