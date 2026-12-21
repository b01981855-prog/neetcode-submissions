class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        
        left = 0
        goodPair = 0

        while left < len(nums):
            right = len(nums) - 1

            while left < right:
                if nums[left] == nums[right]:
                    goodPair += 1
            
                right -= 1
            left += 1

        return goodPair