class Solution:
    def findLucky(self, arr: List[int]) -> int:

        maxLuckyNumber = -1
        
        for i in range(len(arr)):
            count = arr.count(arr[i])

            if count == arr[i]:
                luckyNumber = arr[i]

                if luckyNumber > maxLuckyNumber:
                    maxLuckyNumber = luckyNumber

        return maxLuckyNumber