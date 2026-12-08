class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dic1 = {}
        for x in s1:
            dic1[x] = dic1.get(x, 0) + 1

        dic2 = {}
        left = 0
        end = 0
        while end < len(s2):
            x = s2[end]
            dic2[x] = dic2.get(x, 0) + 1
            if end - left + 1 > len(s1):
                out = s2[left]
                dic2[out] -= 1
                if dic2[out] == 0:
                    del dic2[out]
                left += 1
            if dic1 == dic2:
                return True
            end += 1
        return False