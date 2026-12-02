class Solution:
    def specialArray(self, nums: List[int]) -> int:
        l, r = 0, len(nums)
        while l <= r:
            m = (l + r) // 2
            count = sum(n >= m for n in nums)
            if count == m:
                return m
            elif count > m:
                l = m + 1
            else:
                r = m - 1
        return -1