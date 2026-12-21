# 1411. Number of Ways to Paint N × 3 Grid (Hard)
# https://leetcode.com/problems/number-of-ways-to-paint-n-3-grid/
# Paint an n x 3 grid with 3 colors so that no two adjacent cells
# (sharing an edge) have the same color.
# Return the number of ways modulo 10^9 + 7.

class Solution:
    def numOfWays(self, n: int) -> int:
        MOD = 10**9 + 7
        # a valid row is either "aba" (two colors, ends equal) or "abc" (three colors);
        # each kind has 6 colorings
        aba, abc = 6, 6
        for _ in range(n - 1):
            # how many valid rows of each kind can sit under the previous row
            aba, abc = (3 * aba + 2 * abc) % MOD, (2 * aba + 2 * abc) % MOD
        return (aba + abc) % MOD
