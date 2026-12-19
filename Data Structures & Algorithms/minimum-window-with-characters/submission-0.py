class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ""

        need={}
        for x in range(len(t)):
            c=t[x]
            need[c]=need.get(c,0)+1 

        have=0
        required=len(need)
        length=len(s)+1
        left=0
        finalleft=left
        window={}
        for x in range(len(s)):
            right=x
            c=s[x]
            window[c]=window.get(c,0)+1
            if c in need and window[c]==need[c]:
                have +=1

            while have == required:
                if right-left+1<length:
                    length=right-left+1
                    finalleft=left
                out=s[left]
                window[out]-=1
                if out in need and window[out]<need[out]:
                    have-=1
                left+=1
        if length==len(s)+1:
            return ""
        return s[finalleft : finalleft+length]



                            