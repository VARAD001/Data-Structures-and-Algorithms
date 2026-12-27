class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        fast = max(0, 70 - x)
        take_fast = min(fast, t//fastRate)
        x += take_fast
        t -= take_fast*fastRate
        if x < 70:
            return x
        slow = max(0, 100-x)
        x += min(slow, t//slowRate)
        return x
                
        