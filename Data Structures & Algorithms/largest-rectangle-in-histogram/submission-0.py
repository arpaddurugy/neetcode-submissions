class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        total=0
        stack=[]  #stack [[index, height]]
        index=0
        for x in range(len(heights)):
            index=x
            while stack and stack[-1][1] > heights[x]:
                total=max(total, (x-stack[-1][0])*stack[-1][1])
                index=stack[-1][0]
                stack.pop()

            stack.append([index, heights[x]])
        for x in range(len(stack)):
            total=max(total, (len(heights)-stack[-1][0])*stack[-1][1])
            stack.pop()
        return total