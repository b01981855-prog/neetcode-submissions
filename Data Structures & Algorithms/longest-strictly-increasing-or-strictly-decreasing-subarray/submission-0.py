class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        
        lengthInc = 1
        lengthDec = 1
        maxLengthInc = lengthInc
        maxLengthDec = lengthDec

        
        for i in range(1,len(nums)):

            if nums[i] > nums[i - 1]:
                lengthInc += 1
            else:
                lengthInc = 1 # Resets count for increasing
            if nums[i] < nums[i - 1]:
                lengthDec += 1
            else:
                lengthDec = 1 # Resets count for decreasing

            if lengthInc > maxLengthInc:
                maxLengthInc = lengthInc # Records count so that unaffected by reset
            
            if lengthDec > maxLengthDec:
                maxLengthDec = lengthDec # Records count so that unaffected by reset

        if maxLengthInc > maxLengthDec:
            maxLength = maxLengthInc
        else:
            maxLength = maxLengthDec

        return maxLength