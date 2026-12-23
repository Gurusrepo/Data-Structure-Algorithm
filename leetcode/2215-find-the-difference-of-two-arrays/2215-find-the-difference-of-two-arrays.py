class Solution(object):
    def findDifference(self, nums1, nums2):

        res = []

        temp1 = []
        temp2 = []

        for num in nums1:

            if num not in nums2 and num not in temp1:
                temp1.append(num) 
        res.append(temp1)
        
        for num in nums2 :

            if num not in nums1 and num not in temp2:
                temp2.append(num) 
            
        res.append(temp2) 

        return res
        