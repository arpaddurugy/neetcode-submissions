class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        finalset=set()
        i=1
        for x in nums:
            finalset.add(x)
            if len(finalset)<i:
                return True
            i+=1
        return False