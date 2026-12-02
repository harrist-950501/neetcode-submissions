class TimeMap:

    def __init__(self):
        self.dist = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.dist:
            self.dist[key].append((timestamp, value))
        else:
            self.dist[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        if key in self.dist:
            l, r = 0, len(self.dist[key]) - 1
            while r >= l:
                m = l + (r - l) // 2
                mS = self.dist[key][m][0]
                if mS == timestamp:
                    return self.dist[key][m][1]
                elif mS < timestamp:
                    l = m + 1
                else:
                    r = m - 1
            if r != -1:
                return self.dist[key][r][1]
        return ""
        
