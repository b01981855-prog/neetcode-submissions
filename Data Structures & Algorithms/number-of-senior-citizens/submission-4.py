class Solution:
    def countSeniors(self, details: List[str]) -> int:
        amount = 0
                
        for i in range(len(details)):
            index = len(details[i]) - 1
            left = "0"
            right = "0"
            while index > 0:
                
                if index == 12:
                    right = details[i][index]
                elif index == 11:
                    left = details[i][index]

                age = left + right
                if int(age) > 60:
                    amount += 1
                    left = "0"
                    right = "0"
                    index = 0
                else:
                    index -= 1
            
        return amount