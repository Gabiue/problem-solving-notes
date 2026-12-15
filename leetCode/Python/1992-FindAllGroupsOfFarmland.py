# 1992. Find All Groups of Farmland (Medium)
# https://leetcode.com/problems/find-all-groups-of-farmland/
# Given a binary matrix where 1s form non-adjacent rectangles (groups),
# return [r1, c1, r2, c2] (top-left and bottom-right corners) for each group.

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []
        for r in range(m):
            for c in range(n):
                # top-left corner: farmland with no farmland above it or to its left
                if land[r][c] and (r == 0 or not land[r - 1][c]) and (c == 0 or not land[r][c - 1]):
                    r2 = r
                    while r2 + 1 < m and land[r2 + 1][c]:
                        r2 += 1
                    c2 = c
                    while c2 + 1 < n and land[r][c2 + 1]:
                        c2 += 1
                    res.append([r, c, r2, c2])
        return res
