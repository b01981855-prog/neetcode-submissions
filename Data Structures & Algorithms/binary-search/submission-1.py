class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0
        right = len(nums) - 1
        mid = len(nums) // 2

        while left <= right:
            if nums[left] == target:
                return left
            else:
                left += 1
            if nums[right] == target:
                return right
            else:
                right -= 1
        return -1