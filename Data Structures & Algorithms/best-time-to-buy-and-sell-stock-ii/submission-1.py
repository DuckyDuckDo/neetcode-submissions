
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i, bought):
            if i == len(prices):
                return 0
            
            if (i, bought) in memo:
                return memo[(i, bought)]
            
            # bought
          
            if bought:
                memo[(i, bought)] = max(dfs(i + 1, not bought) + prices[i], dfs(i + 1, bought))
            # Selling
            else:
                memo[(i, bought)] = max(dfs(i + 1, not bought) - prices[i], dfs(i + 1, bought))

            return memo[(i, bought)]
            
        return dfs(0, False)