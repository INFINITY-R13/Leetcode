from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:
        # Step 1: give each ungrouped item a unique group
        group = group[:]          # avoid mutating the input
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        # Step 2: build both graphs
        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    # duplicate edges are fine: counted and removed equally
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        # Kahn's algorithm
        def topo_sort(graph, indeg):
            order = [u for u, d in enumerate(indeg) if d == 0]
            for u in order:       # the list grows while we iterate
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        order.append(v)
            return order if len(order) == len(graph) else []

        # Step 3: sort items and groups
        item_order = topo_sort(item_graph, item_indeg)
        group_order = topo_sort(group_graph, group_indeg)
        if not item_order or not group_order:
            return []

        # Step 4: bucket items by group in topological order
        buckets = [[] for _ in range(total_groups)]
        for item in item_order:
            buckets[group[item]].append(item)

        # Step 5: concatenate in group order
        return [item for g in group_order for item in buckets[g]]
