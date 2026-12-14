class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        s, e = 1, max(piles)
        ans = e

        while s <= e:
            m = (s + e) // 2

            tH = 0
            for p in piles:
                tH += (p + m - 1) // m
            if tH <= h:
                ans = m
                e = m - 1
            else:
                s = m + 1
        return ans

