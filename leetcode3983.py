class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        a = 0  # longest prefix of s matched with no replacement
        b = 0  # longest prefix of s matched with at most one replacement

        for c in t:
            # extend the match that may already have used the replacement
            if b < n and s[b] == c:
                b += 1
            # or spend the replacement now: s[a] becomes c
            b = max(b, a + 1)
            # extend the exact match (after b, so b used the old a)
            if a < n and s[a] == c:
                a += 1

        return b >= n
