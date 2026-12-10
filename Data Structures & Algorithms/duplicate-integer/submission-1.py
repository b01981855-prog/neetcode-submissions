class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        left = 0
        right = len(nums)-1
        temp = None
        while left < right:
          if nums[left] == nums[right] or temp == nums[left]:
            return True
          else:
            temp = nums[left]
            left += 1
        return False