class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a = sorted(map(abs, nums))
        return a[-1] * a[-2] * 10**5
