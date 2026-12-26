class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # O(n^2)
        maxProfit = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                profit = prices[j] - prices[i]
                if profit > maxProfit:
                    maxProfit = profit

        if maxProfit > 0:
            return maxProfit
        else:
            return 0
