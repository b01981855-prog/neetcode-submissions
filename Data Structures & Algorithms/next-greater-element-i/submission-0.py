class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        for i in range(len(nums1)):
            temp = 0

            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    for k in range(j,len(nums2)):
                        if nums2[j] < nums2[k] and temp == 0:
                            nums1[i] = nums2[k]
                            temp = 1
                        
                        if nums2[j] >= nums2[k] and temp == 0:
                            nums1[i] = -1
                
        return nums1