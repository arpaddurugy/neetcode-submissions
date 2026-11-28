class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        j=0
        
        for x in range(0, len(prices)):
            for y in range(x+1,len(prices)):
                if prices[y]-prices[x]>j:
                    j=prices[y]-prices[x]
        return j
                

        