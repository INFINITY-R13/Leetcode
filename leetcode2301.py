from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                a, b = sub[j], s[i + j]
                if a != b and b not in allowed[a]:
                    break
            else:
                return True
        return False
