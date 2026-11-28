class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        listtosort=[]
        for x in nums:
            if x in dic:
                dic[x]+=1
            else:
                dic[x]=1
        
        for x in dic:
            temp=dic.get(x)
            listtosort.append(temp)
        listtosort.sort(reverse=True)
        finallist=[]
        for i in range(k):
            for x in dic:
                if dic.get(x)==listtosort[i]:
                    finallist.append(x)
                    del dic[x]
                    break
        return finallist

