class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        nums.sort()
        def countPairs(diff):
            count = 0
            l = 0
            for r in range(len(nums)):
                while nums[r] - nums[l] > diff:
                    l += 1
                count += r - l
            return count
        l, r = 0, nums[-1] - nums[0]
        while l < r:
            m = (l + r) // 2
            if countPairs(m) >= k:
                r = m
            else:
                l = m + 1
        return l
