class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for index, x in enumerate(nums):
            value = target - x
            
            if value in dic:
                    index1=dic.get(value)
                    index2=index
                    indexes=[int(index1), int(index2)]
                    if index1 == index2:
                        continue
                    return indexes
            dic[x] = index


        