class Solution:
    def isPalindrome(self, s: str) -> bool:
        newlist=[]
        for x in s:
            if not ('a' <= x <= 'z' or 'A' <= x <= 'Z' or '0' <= x <= '9'):
                continue
            x=x.lower()
            
            newlist.append(x)
        left=0
        right=len(newlist)-1
        while left<=right:
            if newlist[left]!=newlist[right]:
                return False
            left+=1
            right-=1
        return True