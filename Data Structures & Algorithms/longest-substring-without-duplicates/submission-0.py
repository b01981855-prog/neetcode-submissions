class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        longestSubArray = 0
        sett = set()
        size = len(s)

        for index in range(size):
            while s[index] in sett:
                sett.remove(s[length])
                length += 1

            window = (index - length) + 1
            longestSubArray = max(longestSubArray, window)
            sett.add(s[index])

        return longestSubArray