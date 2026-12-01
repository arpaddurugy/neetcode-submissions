class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        s=0
        res=0
        dic={0:1}
        for x in nums:
            s+=x
            r=s-k
            if r in dic:
                res+=dic.get(r)
            dic[s]=dic.get(s, 0)+1
        return res
