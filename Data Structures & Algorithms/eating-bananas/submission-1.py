class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        result = right
        while left <= right:
            mid = (left + right) // 2
            total_hours = 0
            for i in range(len(piles)):
                total_hours += piles[i] // mid
                if piles[i] % mid != 0:
                    total_hours += 1
            if total_hours <= h:
                result = mid
                right = mid - 1
            else:
                left = mid + 1
        return result