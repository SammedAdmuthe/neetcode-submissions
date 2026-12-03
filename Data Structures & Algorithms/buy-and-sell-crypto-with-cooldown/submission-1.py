class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        dp = {}

        def getProfit(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i, buying)]

            skip = getProfit(i+1, buying)
            buy, sell = 0, 0
            if buying:
                buy = -prices[i] + getProfit(i+1, not buying)
            else:
                sell = prices[i] + getProfit(i+2, not buying)
            
            dp[(i, buying)] = max(buy, skip, sell)
            return dp[(i, buying)]
        
        return getProfit(0, True)