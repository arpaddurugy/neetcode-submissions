class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums)>1:
            left=nums[:len(nums)//2]
            right=nums[len(nums)//2:]
            left=self.sortArray(left)
            right=self.sortArray(right)

            l=0
            r=0
            finallist=[]
            while l<len(left) and r<len(right):
                if left[l]<=right[r]:
                    finallist.append(left[l])
                    l+=1
                else:
                    finallist.append(right[r])
                    r+=1
            while l<len(left):
                finallist.append(left[l])
                l+=1
            while r<len(right):
                finallist.append(right[r])
                r+=1
            return finallist


        else:
            return nums