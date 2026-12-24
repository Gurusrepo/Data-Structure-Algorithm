class Solution(object):
    def getCommon(self, nums1, nums2):
        
        min_val = float('inf')
        for i in nums1 :
            
            left = 0 
            right = len(nums2) -1

            while left <= right:

                mid = (left + right) // 2

                if nums2[mid] == i:
                    min_val = min(min_val, i)
                    break

                elif nums2[mid] < i:
                    left = mid + 1

                else:
                    right = mid - 1
        
        return min_val if min_val != float('inf') else -1
        

        