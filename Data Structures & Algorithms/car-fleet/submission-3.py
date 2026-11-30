class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = sorted(zip(position, speed), reverse=True)
        fleetC = 0
        aheadT = 0

        for p, s in pairs:
            t = (target - p) / s
            if aheadT == 0 or aheadT < t:
                fleetC += 1
                aheadT = t

        return fleetC