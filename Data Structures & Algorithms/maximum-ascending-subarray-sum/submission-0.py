class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        # Complexity O(n^3)
        res = []

        for i in range(len(nums)):
            for j in range(i + 1, len(nums) + 1):
                subArray = nums[i:j]
                temp = subArray[0]
                sum = subArray[0]
                for k in range(1,len(subArray)):
                    
                    if subArray[k] > temp:
                        temp = subArray[k]
                        sum = sum + subArray[k]
                    else:
                        temp = subArray[k]
                        sum = 0
                        
                res.append(sum)
        
        return max(res)
