class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        m = 0
        i = 0

        for j in range(len(prices)):
            if prices[j] < prices[i]:
                i = j
            s = prices[j] - prices[i]
            m = max(m, s)

        return m
