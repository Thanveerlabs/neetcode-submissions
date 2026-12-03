class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        items.sort()
        maxBeauty = 0
        for item in items:
            maxBeauty = max(maxBeauty, item[1])
            item[1] = maxBeauty
        res = []
        for q in queries:
            l, r = 0, len(items) - 1
            best = 0
            while l <= r:
                m = (l + r) // 2
                if items[m][0] <= q:
                    best = items[m][1]
                    l = m + 1
                else:
                    r = m - 1
            res.append(best)
        return res