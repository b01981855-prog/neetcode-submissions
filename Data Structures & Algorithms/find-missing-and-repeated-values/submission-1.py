class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        
        allNumbers = []
        repeatedList = []
        index = 1
        
        while index <= len(grid)*len(grid):
            allNumbers.append(index)
            index += 1

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                indexRecord = grid[i][j]

                if indexRecord in repeatedList: # If a number is already in the list, it is the repeated number
                    repeatedNumber = indexRecord              
                repeatedList.append(indexRecord) # Record each occurrence of a number

                if indexRecord in allNumbers: # Since there is only one missing number, remove each occurence of an existent number                
                    allNumbers.remove(indexRecord)

        missingNumber = allNumbers[0] # The missing number is the number not seen

        return [repeatedNumber, missingNumber]