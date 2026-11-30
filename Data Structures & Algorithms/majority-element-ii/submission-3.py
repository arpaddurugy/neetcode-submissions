class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        finallist=[]   
        dic={}
        for x in nums:
            dic[x]=dic.get(x,0)+1       #Boyer-Moore Voting

            if len(dic)<=2:
                continue
            newdic={}
            for n, c in dic.items():
                if c>1:
                    newdic[n]=c-1
            dic=newdic
        for n in dic:
            if nums.count(n) > len(nums)//3:
                finallist.append(n)
        return finallist
                

        