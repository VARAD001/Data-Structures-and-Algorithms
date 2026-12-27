class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            if x < 70:
                if fastRate <= t:
                    x += 1
                    t -= fastRate
                else:
                    break
            else:
                if slowRate <= t:
                    x += 1
                    t -= slowRate
                else:
                    break
        return x
                
        