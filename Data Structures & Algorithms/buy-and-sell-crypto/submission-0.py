class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prof = 0
        for i in range(len(prices)):
            current = prices[i]
            for j in range(len(prices)):
                if((prices[j]-current)>prof and i<=j):
                    prof = prices[j]-current
        return prof

        