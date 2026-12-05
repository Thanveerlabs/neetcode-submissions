class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        nums.sort()
        def canFormPairs(limit):
            count = 0
            i = 0
            while i < len(nums) - 1:
                if nums[i + 1] - nums[i] <= limit:
                    count += 1
                    i += 2
                else:
                    i += 1
            return count >= p
        l, r = 0, nums[-1] - nums[0]
        while l < r:
            m = (l + r) // 2
            if canFormPairs(m):
                r = m
            else:
                l = m + 1
        return l
        