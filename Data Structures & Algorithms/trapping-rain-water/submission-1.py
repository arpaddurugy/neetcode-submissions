class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        right=[0]*n
        h=0  
        for x in range(n-1, -1,-1):
            if height[x]>h:
                h=height[x]
            right[x]=h


        left=0
        total=0
        for x in range(len(height)):
            if height[x]>left:
                left=height[x]
            level=min(left, right[x])
            total+=level-height[x]
        return total