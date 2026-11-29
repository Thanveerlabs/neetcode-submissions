class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        res = 0
        for i, num in enumerate(nums):
            left = lower - num
            right = upper - num
            l, r = i + 1, len(nums)
            while l < r:
                m = (l + r) // 2
                if nums[m] < left:
                    l = m + 1
                else:
                    r = m
            start = l
            l, r = i + 1, len(nums)
            while l < r:
                m = (l + r) // 2
                if nums[m] <= right:
                    l = m + 1
                else:
                    r = m
            res += l - start
        return res