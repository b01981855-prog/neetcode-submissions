class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        # O(n)
        finishTime = customers[0][0]
        timeArray = []

        for i in range(len(customers)):
            
            if finishTime > customers[i][0]: # If finish time is greater than arrival time
                finishTime = finishTime + customers[i][1] # Begins at finish time
                waitingTime = finishTime - customers[i][0]
            else:
                finishTime = customers[i][0] + customers[i][1] # Begins at arrival
                waitingTime = finishTime - customers[i][0]

            timeArray.append(waitingTime)

        average = sum(timeArray) / len(timeArray)
        return average