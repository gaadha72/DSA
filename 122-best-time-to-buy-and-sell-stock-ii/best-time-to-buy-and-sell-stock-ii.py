class Solution(object):
    def maxProfit(self, prices):
        profit=0
        add=0
        total_profit=0
        for i in range (len(prices)-1):
            if prices[i]<prices[i+1]:
                add=prices[i+1]
                profit=prices[i+1]-prices[i]
                total_profit+=profit
        return total_profit
        