# 3964. Minimum Lights to Illuminate a Road (Medium)
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# lights[i] = v > 0 is a bulb lighting positions i - v .. i + v on a road of length n.
# Each extra bulb you install lights j - 1 .. j + 1.
# Return the minimum number of extra bulbs so every position is lit.

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        # difference array: +1 where a bulb's range starts, -1 right after it ends
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        added = 0
        lit = 0             # how many existing bulbs cover position p
        covered_until = -1  # last position lit by the bulbs we installed
        for p in range(n):
            lit += diff[p]
            if lit == 0 and p > covered_until:
                # greedy: the first dark spot gets a bulb one step to its right,
                # which lights p, p + 1 and p + 2 (as far ahead as possible)
                added += 1
                covered_until = p + 2
        return added
