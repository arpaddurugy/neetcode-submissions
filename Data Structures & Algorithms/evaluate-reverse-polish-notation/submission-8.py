class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        left=tokens[0]
        right=0
        s=["+","-","*","/"]
        stack=[]

        for x in range(0,len(tokens)):
            if tokens[x] in s:
                if tokens[x]==s[0]:
                    stack.append(int(stack.pop())+int(stack.pop()))
                    
                if tokens[x]==s[1]:
                    stack.append((int(stack.pop())*-1)+int(stack.pop()))
                if tokens[x]==s[2]:
                    stack.append(int(stack.pop())*int(stack.pop()))
                if tokens[x]==s[3]:
                    b=int(stack.pop())
                    a=int(stack.pop())
                    stack.append(a/b)
                continue
            if tokens[x] not in s:
                stack.append(tokens[x])
        return int(stack.pop())

