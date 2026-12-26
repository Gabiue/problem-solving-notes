# 3842. Toggle Light Bulbs (Easy)
# https://leetcode.com/problems/toggle-light-bulbs/
# 100 bulbs start off; each number in the array toggles that bulb.
# Return the bulbs left on, sorted in ascending order.

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)

        return sorted(on)
