class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b=0
        holding=False
        s=0
        profit=0
        for x in range(len(prices)-1):
            if prices[x]<prices[x+1] and holding==False:
                b=prices[x]
                holding=True
            if prices[x]>prices[x+1] and prices[x]>b and holding==True:
                s=prices[x]
                profit+=s-b
                b=0
                s=0
                holding=False
        if holding==True:
            s=prices[len(prices)-1]
            profit+=s-b
        return profit
            
