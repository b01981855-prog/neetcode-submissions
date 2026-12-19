class Solution:
    def countSeniors(self, details: List[str]) -> int:
        amount = 0
                
        for i in range(len(details)):
            index = len(details[i]) - 1
  
            right = details[i][index]
            left = details[i][index]

            age = left + right
            if int(age) > 60:
                amount += 1
                index = 0
            else:
                index -= 1           
        return amount
