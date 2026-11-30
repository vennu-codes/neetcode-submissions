class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        if n <= 1:
            return 0
        
        l = 0
        r = 1
        
        maxx = 0

        while r < n:
            profit = prices[r] - prices[l]
            if profit < 0:
                l = r
            else:
                maxx = max(maxx, profit)
            r += 1
        
        return maxx