class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 0
        res = 0
        while r < len(prices):
            while r < len(prices) - 1 and prices[r] <= prices[r + 1]:
                r += 1
            
            res += prices[r] - prices[l]
            r += 1
            l = r
        return res

            
            
