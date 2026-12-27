class Solution:
    def maxProfit(self, prices):
        low = prices[0]
        profit = 0
        for p in prices:
            low = min(low, p)
            profit = max(profit, p-low)
        return profit