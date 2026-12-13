class Solution:
    def isPalindrome(self, s: str) -> bool:
        lst = []
        for char in s:
            if char.isalnum():
                lst.append(char.lower())
        
        left = 0
        right = len(lst) - 1

        while left < right:  
            if lst[left] != lst[right]:
                return False
            else:
                left+=1
                right-=1
        return True