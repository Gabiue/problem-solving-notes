# 2262. Total Appeal of A String (Hard)
# https://leetcode.com/problems/total-appeal-of-a-string/
# The appeal of a string is its number of distinct characters.
# Return the sum of the appeals of all substrings of s.

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}  # char -> index of its previous occurrence
        total = 0
        for i, ch in enumerate(s):
            # s[i] adds 1 to every substring where it is the first copy of ch:
            # start in (last[ch], i] and end in [i, n-1]
            total += (i - last.get(ch, -1)) * (n - i)
            last[ch] = i
        return total
