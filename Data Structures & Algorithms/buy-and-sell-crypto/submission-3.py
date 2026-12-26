class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        high = 0
        p1 = 0
        
        for p2 in range(len(prices)):
            profit = prices[p2] - prices[p1] #sell today
            high = max(high, profit)    #does selling today give us the most profit
            if prices[p2] < prices[p1]: #is today's price the lowest ever
                p1 = p2                 #if yes, set p1 to it and continue expanding p2

        return high



            



        