class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p = 0
        i = 0

        for j in range(len(prices)):
            if prices[j] < prices[i]:
                i = j
            
            p = max(p, prices[j] - prices[i])

        return p

