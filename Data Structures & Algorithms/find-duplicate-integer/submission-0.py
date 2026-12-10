class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        l, r = 1, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            count = 0
            for n in nums:
                if n <= m:
                    count += 1
            if count > m:
                r = m
            else:
                l = m + 1
        return l