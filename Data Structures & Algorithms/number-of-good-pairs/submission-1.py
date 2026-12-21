class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        
        goodPair = 0

        for i in range(len(nums)):
            right = len(nums) - 1
            
            while i < right:
                if nums[i] == nums[right]:
                    goodPair += 1
                right -= 1

        return goodPair