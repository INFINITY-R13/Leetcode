class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i]: length of the arithmetic run ending at i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        # right[i]: length of the arithmetic run starting at i
        right = [2] * n
        right[n-1] = 1
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        # Case 1: extend the best run by one
        ans = min(n, max(left) + 1)

        # Case 2: replace nums[i] to join both sides
        for i in range(1, n-1):
            gap = nums[i+1] - nums[i-1]
            if gap % 2:
                continue
            d = gap // 2

            l = 1
            if i >= 2 and nums[i-1] - nums[i-2] == d:
                l = left[i-1]

            r = 1
            if i + 2 < n and nums[i+2] - nums[i+1] == d:
                r = right[i+1]

            ans = max(ans, l + 1 + r)

        return ans
