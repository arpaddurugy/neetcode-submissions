class TimeMap:

    def __init__(self):
        self.time = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time:
            self.time[key]=[]
        self.time[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        x=""
        if key not in self.time:
            return x
        v=self.time.get(key)
        left=0
        right=len(v)-1
        while left <= right:
            mid=(left+right)//2
            if v[mid][0]==timestamp:
                return v[mid][1]
            elif v[mid][0]>timestamp:
                right=mid-1
            elif v[mid][0]<timestamp:
                x=v[mid][1]
                left=mid+1
        return x

            
        
