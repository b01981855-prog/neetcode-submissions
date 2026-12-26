class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # O(n log n)
        if len(prices) <= 1:
            return 0

        mid = len(prices) // 2

        pricesLeft = prices[:mid]
        pricesRight = prices[mid:]

        maxProfitLeft = self.maxProfit(pricesLeft)
        maxProfitRight = self.maxProfit(pricesRight)

        maxProfitLeftRight = max(pricesRight) - min(pricesLeft)

        return max(
            maxProfitLeft,
            maxProfitRight,
            maxProfitLeftRight
        )