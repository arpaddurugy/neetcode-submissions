class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        for x in nums:
            if x in dic:
                dic[x]+=1 
            else:
                dic[x]=1
        finallist=[]
        for key in dic:
            finallist.append(dic.get(key))
        finallist.sort(reverse=True)
        outlist=[]
        for x in range(0, k, 1):
            for key in dic:
                if dic[key]==finallist[x]:
                    outlist.append(key)
                    del dic[key]
                    break
                    
        return outlist
            
                
        