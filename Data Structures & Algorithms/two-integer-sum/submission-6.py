class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        finallist=[]
        for index, x in enumerate(nums):
            if x in dic:
                finallist.append(dic.get(x))
                finallist.append(index)
                return finallist
            y=target - x
            dic[y]= index

