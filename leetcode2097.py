from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)  # out - in

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Start at the node with out - in == 1, else any node
        start = pairs[0][0]
        for node, d in degree.items():
            if d == 1:
                start = node
                break

        # Iterative Hierholzer's
        result = []
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                stack.pop()
                if stack:
                    result.append([stack[-1], node])

        result.reverse()
        return result
