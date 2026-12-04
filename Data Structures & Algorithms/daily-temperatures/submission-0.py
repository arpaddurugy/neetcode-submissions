class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        finallist=[[temperatures[0],0]]
        res=[0]*len(temperatures)
        
        for x in range(0, len(temperatures)):
            while finallist and temperatures[x]>finallist[-1][0] :
                res[finallist[-1][1]]=(x-finallist[-1][1])
                finallist.pop()
                
            finallist.append([temperatures[x],x])
            if temperatures[x]<finallist[-1][0]:
                finallist.append([temperatures[x],x])
        return res
