class Solution:
    def countSeniors(self, details: List[str]) -> int:
        amount = 0
                
        for i in range(len(details)):
            right = details[i][12]
            left = details[i][11]

            age = left + right
            if int(age) > 60:
                amount += 1
                index = 0
            else:
                index -= 1           
        return amount
