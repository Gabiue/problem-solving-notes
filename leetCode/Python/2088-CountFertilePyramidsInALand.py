# 2088. Count Fertile Pyramids in a Land (Hard)
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Given a binary grid (1 = fertile), count all pyramids (apex on top, widening
# downward) and inverse pyramids (apex at bottom) of height >= 2 made only of 1s.

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            below = [0] * n  # dp of the row below: tallest pyramid with apex there
            total = 0
            for r in range(m - 1, -1, -1):
                cur = [0] * n
                for c in range(n):
                    if g[r][c]:
                        if r == m - 1 or c == 0 or c == n - 1:
                            cur[c] = 1  # no room to grow: only the apex itself
                        else:
                            cur[c] = 1 + min(below[c - 1], below[c], below[c + 1])
                        total += cur[c] - 1  # heights 2..dp each form one pyramid
                below = cur
            return total

        # an inverse pyramid is a normal pyramid in the upside-down grid
        return count(grid) + count(grid[::-1])
