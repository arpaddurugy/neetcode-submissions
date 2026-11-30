class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        finallist=[]
        secondary=[]
        dic={}
        for x in nums:
            dic[x]=dic.get(x,0)+1
       
        k=0
        for x in dic:
            if dic.get(x)>len(nums)/3:
                finallist.append(x)
                k+=1
        return finallist
        