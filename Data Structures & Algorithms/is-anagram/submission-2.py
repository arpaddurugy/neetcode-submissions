class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1=[]
        list2=[]
        for x in s:
            list1.append(x)
        for x in t:
            list2.append(x)
        if Counter(list1) == Counter(list2):
            return True
        return False