class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time-Complexity O(n^2)
        intersection = []

        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    if nums1[i] not in intersection:
                        intersection.append(nums1[i])
        return intersection