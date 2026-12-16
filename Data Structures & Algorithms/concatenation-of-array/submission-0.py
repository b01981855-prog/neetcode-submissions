class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        ans = []
        index = 0
        while index < 2:
            for i in range(n):
                ans.append(nums[i])
            index += 1
        return ans