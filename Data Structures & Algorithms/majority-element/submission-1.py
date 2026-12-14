class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        uniqueNums = set(nums)
        uniqueNumsList = []

        for index in uniqueNums:
            uniqueNumsList.append(index)

        for i in range(len(uniqueNumsList)):
            count = nums.count(uniqueNumsList[i])
            if count > len(nums) // 2:
              majElem = uniqueNumsList[i]

        return majElem