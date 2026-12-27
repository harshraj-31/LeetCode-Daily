class Solution:
    def trafficSignal(self, timer: int) -> str:   # rename to match the starter code
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"