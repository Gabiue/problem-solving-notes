# 1201. Ugly Number III (Medium)
# https://leetcode.com/problems/ugly-number-iii/
# An ugly number is a positive integer divisible by a, b, or c.
# Return the nth ugly number.

from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)

        def count(x):
            # how many ugly numbers are <= x (inclusion-exclusion: add singles, remove pairs, re-add the triple)
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc

        lo, hi = 1, 2 * 10**9  # the answer is guaranteed to be in this range
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid  # mid is enough, the answer is mid or smaller
            else:
                lo = mid + 1
        return lo
