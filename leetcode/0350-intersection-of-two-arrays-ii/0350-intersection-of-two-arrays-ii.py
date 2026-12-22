class Solution(object):
    def intersect(self, nums1, nums2):
        res = []

        hash_map = {}
        
        if len(nums1) < len(nums2):

            for i in range(len(nums1)):
                hash_map[nums1[i]] = hash_map.get(nums1[i],0) + 1 
             
            for j in range(len(nums2)):
                if nums2[j] in hash_map :
                    hash_map[nums2[j]] -= 1 
                    if hash_map[nums2[j]] >= 0 :
                        res.append(nums2[j])  
        
        else :

            for i in range(len(nums2)):
                hash_map[nums2[i]] = hash_map.get(nums2[i],0) + 1 
             
            for j in range(len(nums1)):
                if nums1[j] in hash_map :
                    hash_map[nums1[j]] -= 1 
                    if hash_map[nums1[j]] >= 0 :
                        res.append(nums1[j])  


        return res