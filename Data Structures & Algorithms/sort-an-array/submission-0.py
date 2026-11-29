class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        k=1
        while k!=0:
            k=0
            for x in range(len(nums)-1):
                if nums[x]>nums[x+1]:
                    y=nums[x+1]
                    nums[x+1]=nums[x]
                    nums[x]=y
                    k+=1
        return nums