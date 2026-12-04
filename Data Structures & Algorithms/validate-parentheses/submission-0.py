class Solution:
    def isValid(self, s: str) -> bool:
        pairs={"(":")", "[":"]", "{":"}",}
        stack=[]
        for x in range(len(s)):

            if stack and pairs.get(stack[-1])==s[x]:
                stack.pop()
                continue
            stack.append(s[x])
        if stack:
            return False
        else:
            return True