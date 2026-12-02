# 1202. Smallest String With Swaps (Medium)
# https://leetcode.com/problems/smallest-string-with-swaps/
# Characters at each pair of indices can be swapped any number of times.
# Return the lexicographically smallest string reachable with those swaps.

from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            parent[find(a)] = find(b)  # a and b end up in the same group

        groups = defaultdict(list)  # root -> indices in that group
        for i in range(len(s)):
            groups[find(i)].append(i)

        # inside a group any order is reachable, so put its letters back sorted
        res = list(s)
        for idx in groups.values():
            for i, c in zip(idx, sorted(s[i] for i in idx)):  # idx is already in increasing order
                res[i] = c
        return "".join(res)
