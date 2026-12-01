class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for x in range(len(nums)):
            if nums[x]<0:
                nums[x]=0
        
        for x in range(len(nums)):
            k=abs(nums[x])
            if 1<=k<=len(nums):
                if nums[k-1]>0:
                    nums[k-1]*=-1
                elif nums[k-1]==0:
                    nums[k-1]=-1*(len(nums)+1)

        for x in range(1, len(nums)+1):
            if nums[x-1]>=0:
                return x
            

        return len(nums)+1