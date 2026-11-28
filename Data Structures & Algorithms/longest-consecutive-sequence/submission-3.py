class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        finalset=set()
        res=0
        count=0
        for x in nums:
            finalset.add(x)
        for x in finalset:
            if x-1 not in finalset:
                count =1
                while x+count in finalset:
                    count+=1
                res=max(res, count)
        return res