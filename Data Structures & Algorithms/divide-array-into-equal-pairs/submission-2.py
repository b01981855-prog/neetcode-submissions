class Solution:
    def divideArray(self, nums: List[int]) -> bool:

        nums.sort()
        count = 0
        i = 0

        while i < (len(nums)):        
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    i = j
                    count += 1
                    break 
            i += 1
                  
        if count == len(nums) / 2:
            return True
        else:
            return False          