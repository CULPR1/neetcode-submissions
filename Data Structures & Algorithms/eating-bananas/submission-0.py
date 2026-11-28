import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_val = max(piles)
        l = 1
        r = max_val
        min_rate = 0
        while(l <= r):
            mid = (r + l)//2
            hours = 0
            for k in piles:
                hours += math.ceil(k/mid)
            print(hours,mid)
            if hours <= h:
                min_rate = mid
                r = mid - 1

            else:
                l = mid + 1


        return min_rate
