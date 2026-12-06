class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        top=0
        for x in piles:
            if x>top:
                top=x
        start=1
        end=top+1
        t=top
        while start<end:
            time=0
            mid=(end+start)//2
            for x in piles:
                time += (x + mid - 1) // mid

            if time<=h:
                t=mid
                end=mid
            if time>h:
                start=mid+1
                
        return t