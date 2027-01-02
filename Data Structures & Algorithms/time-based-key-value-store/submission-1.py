class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        
        self.store[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        

        values = self.store.get(key,[])   #finding the key(single) in our store and it will return all the (THOSE KEYs) stored in the values 
        #So values will become an array of values with the lookup variable (KEY) in it and then we can iterate over it for timestamp
        l = 0
        r = len(values) - 1
        res = ""
        while l<=r:

            mid = (l+r) // 2

            if values[mid][1] <= timestamp:
                res = values[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        return res