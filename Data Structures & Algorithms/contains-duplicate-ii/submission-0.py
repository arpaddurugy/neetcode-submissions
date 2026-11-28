class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = {}
        for index, x in enumerate(nums):
            if x in dic and abs(index - dic.get(x))<=k:
                return True


            dic[x]=(index)
        return False

        