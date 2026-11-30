from typing import List


class Solution:

  def minimumSize(self, nums: List[int], maxOperations: int) -> int:
    def operations_needed(max_bag_size: int) -> int:
      ops = 0
      for balls in nums:
        if balls > max_bag_size:
          ops += (balls - 1) // max_bag_size
      return ops

    left, right = 1, max(nums)
    answer = right

    while left <= right:
      mid = left + (right - left) // 2
      if operations_needed(mid) <= maxOperations:
        answer = mid
        right = mid - 1
      else:
        left = mid + 1

    return answer