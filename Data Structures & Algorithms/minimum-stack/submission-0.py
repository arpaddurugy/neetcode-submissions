class MinStack:

    def __init__(self):
        self.finallist=[]

    def push(self, val: int) -> None:
        self.finallist.append(val)

    def pop(self) -> None:
        self.finallist.pop()

    def top(self) -> int:
        return self.finallist[len(self.finallist)-1]

    def getMin(self) -> int:
        return min(self.finallist)
