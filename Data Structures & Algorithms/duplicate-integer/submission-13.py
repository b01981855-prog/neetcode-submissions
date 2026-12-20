class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == 0:
            return False

        left = 0
        right = len(nums)-1
        temp = nums[right]
        
        while left < right:
          if nums[left] == nums[right] or temp == nums[left]:
            return True
          else:
            temp = nums[left]
            left += 1
        return False