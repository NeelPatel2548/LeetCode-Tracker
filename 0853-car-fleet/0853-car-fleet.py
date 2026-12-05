class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        lead_time = 0.0

        for p, s in sorted(zip(position, speed), reverse=True):
            t = (target - p) / s
            if t > lead_time:
                fleets += 1
                lead_time = t

        return fleets