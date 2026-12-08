from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_diff = float('inf')
        best_index = 0

        for i, x in enumerate(nums):
            prefix += x
            left_avg = prefix // (i + 1)

            remaining = n - i - 1
            right_avg = (total - prefix) // remaining if remaining else 0

            diff = abs(left_avg - right_avg)
            if diff < best_diff:  # strict < keeps the smallest index on ties
                best_diff = diff
                best_index = i

        return best_index
