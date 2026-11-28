class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*len(nums)
        sufix=[1]*len(nums)
        for x in range(1, len(nums), 1):
            prefix[x]=prefix[x-1]*nums[x-1]
        for x in range(len(nums)-2, -1, -1):
            sufix[x]=sufix[x+1]*nums[x+1]
        finallist=[]
        for x in range(0, len(nums),1):
            finallist.append(prefix[x]*sufix[x])
        return finallist
        