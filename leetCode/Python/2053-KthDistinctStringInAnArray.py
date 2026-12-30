# 2053. Kth Distinct String in an Array (Easy)
# https://leetcode.com/problems/kth-distinct-string-in-an-array/
# A distinct string appears exactly once in the array.
# Return the kth distinct one in array order, or "" if there are fewer than k.

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        for s in arr:
            count[s] = count.get(s, 0) + 1

        for s in arr:
            if count[s] == 1:
                k -= 1
                if k == 0:
                    return s

        return ''
