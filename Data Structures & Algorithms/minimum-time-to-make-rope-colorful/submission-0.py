from typing import List
class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        total_time = 0
        max_time = neededTime[0]

        for i in range(1, len(colors)):
            if colors[i] == colors[i - 1]:
                if neededTime[i] < max_time:
                    total_time += neededTime[i]
                else:
                    total_time += max_time
                    max_time = neededTime[i]
            else:
                max_time = neededTime[i]

        return total_time
