class Solution:
    def findLucky(self, arr: List[int]) -> int:

        maxLuckyNumber = -1
        index = 0
        
        while index < len(arr):
            count = arr.count(arr[index])

            if count == arr[index]:
                luckyNumber = arr[index]

                if luckyNumber > maxLuckyNumber:
                    maxLuckyNumber = luckyNumber
            index += 1

        return maxLuckyNumber