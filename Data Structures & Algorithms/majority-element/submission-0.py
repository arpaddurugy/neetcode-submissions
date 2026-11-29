class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dic={}
        for x in nums:
            dic[x]=dic.get(x,0)+1
        big=max(dic.values())
        for x in dic.keys():
            if dic.get(x)==big:
                return x