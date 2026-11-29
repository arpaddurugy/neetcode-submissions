class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=1
        while k!=0:
            k=0
            for x in range(len(nums)-1):
                if nums[x]>nums[x+1]:
                    y=nums[x]
                    nums[x]=nums[x+1]
                    nums[x+1]=y
                    k+=1
        return nums