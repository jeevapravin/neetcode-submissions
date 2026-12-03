class Solution:
    def numWaterBottles(self, n: int, m: int) -> int:
        d = n
        emp = n

        while emp >= m:
            full = emp // m
            emp = emp % m
            d += full
            emp += full

        return d