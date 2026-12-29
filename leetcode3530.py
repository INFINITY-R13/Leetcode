from typing import List
import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n                      # prerequisite mask of each node
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        cnt = np.zeros(size, np.int8)      # number of set bits in each mask
        for i in range(n):
            cnt[1 << i : 2 << i] = cnt[: 1 << i] + 1

        dp = np.full(size, -1, np.int32)   # -1 = unreachable
        dp[0] = 0

        for k in range(n):
            layer = np.flatnonzero((cnt == k) & (dp >= 0))
            base = dp[layer]

            for v in range(n):
                # v is not placed yet, and all its prerequisites are
                ok = ((layer & (1 << v)) == 0) & ((layer & pre[v]) == pre[v])
                nxt = layer[ok] | (1 << v)
                dp[nxt] = np.maximum(dp[nxt], base[ok] + score[v] * (k + 1))

        return int(dp[-1])
