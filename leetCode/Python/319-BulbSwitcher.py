# 319. Bulb Switcher (Medium)
# https://leetcode.com/problems/bulb-switcher/
# n bulbs start off; on round i every i-th bulb is toggled.
# Return how many bulbs are on after n rounds.

from math import isqrt

class Solution:
    def bulbSwitch(self, n: int) -> int:
        # bulb k is toggled once per divisor; only perfect squares have an odd count
        return isqrt(n)
