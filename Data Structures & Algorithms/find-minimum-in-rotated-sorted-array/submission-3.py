class Solution:
    def findMin(self, nums: List[int]) -> int:
        mid=0
        left=0
        right=len(nums)-1
        while left<right:
            mid = (right+left)//2
            l=nums[left]
            m=nums[mid]
            r=nums[right]
            if m>r and right==left+1:
                return r
            elif m<r and right==left+1:
                return m

            if m>r:
                left=mid
            elif m<r:
                right=mid
            
        return nums[mid]