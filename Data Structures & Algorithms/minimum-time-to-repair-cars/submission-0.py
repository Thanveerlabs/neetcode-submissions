from math import isqrt
class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        def canRepair(time):
            count = 0
            for r in ranks:
                count += isqrt(time // r)
            return count >= cars
        l, r = 1, min(ranks) * cars * cars
        while l < r:
            m = (l + r) // 2
            if canRepair(m):
                r = m
            else:
                l = m + 1
        return l