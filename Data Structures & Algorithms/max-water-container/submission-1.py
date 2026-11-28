class Solution:
    def maxArea(self, heights: List[int]) -> int:
        container = 0
        left=0
        height1=0
        right=len(heights)-1
        while left < right:        
                
            width=right-left
            height1=min(heights[left], heights[right])
            container = max(container, width*height1)
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
        return container


