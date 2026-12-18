class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        missingNumbers = []
        allNums = []
        
        for i in range(len(nums)):
            allNums.append(i+1)
            
        for index in allNums:
            if index not in nums:
                missingNumbers.append(index)

        return missingNumbers