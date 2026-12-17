class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        
        currentSum = nums[0]
        maxSum = currentSum

        for i in range(1,len(nums)):

            if nums[i] > nums[i - 1]:
                currentSum = currentSum + nums[i]
            else:
                currentSum = nums[i]

            if currentSum > maxSum:
                maxSum = currentSum

        return maxSum