class MyHashMap:

    def __init__(self):
        self.finallist = []

    def put(self, key: int, value: int) -> None:
        for x in self.finallist:
            if x[0] == key:
                x[1] = value          
                return
        self.finallist.append([key, value])   

    def get(self, key: int) -> int:
        for x in self.finallist:
            if x[0] == key:
                return x[1]
        return -1                     

    def remove(self, key: int) -> None:
        for x in self.finallist:
            if x[0] == key:
                self.finallist.remove(x)
                return                

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)