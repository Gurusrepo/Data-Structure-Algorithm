import heapq
import math 

class Triplet(object):
    def __init__(self,root,x,y):
        self.root = root 
        self.x = x 
        self.y = y 
    
    def __lt__(self,other) :
        return self.root < other.root

class Solution(object):
    def kClosest(self, points, k):

        heap = []
        for x,y in points :
            
            dist = math.sqrt(x*x + y*y) 
            heapq.heappush(heap, Triplet(dist,x,y)) 
        
        res =[] 

        for i in range(k) : 

            triplet = heapq.heappop(heap) 
            res.append([triplet.x,triplet.y])
        

        return res
