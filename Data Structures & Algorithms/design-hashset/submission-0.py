class MyHashSet:

    def __init__(self):
        self.finallist=[]

    def add(self, key: int) -> None:
        if key not in self.finallist:
            self.finallist.append(key)
            

    def remove(self, key: int) -> None:
        if key in self.finallist:
            self.finallist.remove(key)
    def contains(self, key: int) -> bool:
        if key in self.finallist:
            return True
        else:
            return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)