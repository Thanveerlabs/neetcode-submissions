import math
from typing import List

class Solution:
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:
        def can_distribute(max_per_store: int) -> bool:
            stores_needed = 0
            for q in quantities:
                stores_needed += math.ceil(q / max_per_store)
                if stores_needed > n:
                    return False
            return True

        left, right = 1, max(quantities)
        ans = right

        while left <= right:
            mid = left + (right - left) // 2
            if can_distribute(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans