class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = prices[0]
        ans = 0

        for i in range(1, len(prices)):
            minimum = min(minimum, prices[i])
            profit = prices[i] - minimum
            ans = max(ans, profit)

        return ans