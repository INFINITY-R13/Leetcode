class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = cover = dark = 0
        for i in range(n):
            cover += diff[i]
            if cover == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0

        return ans + (dark + 2) // 3   # trailing dark stretch
