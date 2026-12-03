class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        finallist=[]

        for x in range(len(nums)-1):
            if x>0 and nums[x]==nums[x-1]:
                continue
            if nums[x]>0:
                break
            a=-nums[x]
            left=x+1
            right=len(nums)-1
            while left<right:
                if nums[left]+nums[right]==a:
                    finallist.append([nums[x],nums[left], nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                elif nums[left]+nums[right]>a:
                    right-=1
                else:
                    left+=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
        return finallist