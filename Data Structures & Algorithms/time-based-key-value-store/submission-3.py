class TimeMap:

    def __init__(self):
        self.directory = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.directory:
            self.directory[key] = []
        self.directory[key].append([timestamp,value])


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.directory:
            return ""
        arr = self.directory[key]
        l = 0
        r = len(arr) - 1
        res = ""
        while (l <= r):
            mid = (r + l)//2
            if arr[mid][0]  <= timestamp:
                res =  arr[mid][1]
                l = mid + 1
            else:
                r = mid - 1

        return res