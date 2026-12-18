class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            indexRight = i + 1

            if i > 0:
                indexLeft = i - 1
            else:
                indexLeft = i

            sumRight = 0
            sumLeft = 0

            while indexRight < len(nums):
                sumRight = sumRight + nums[indexRight]
                indexRight += 1
            if indexLeft > 0:
                while indexLeft >= 0:
                    sumLeft = sumLeft + nums[indexLeft]
                    indexLeft -= 1

            if sumRight == sumLeft:
                return i

        return -1