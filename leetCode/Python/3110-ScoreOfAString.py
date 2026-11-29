# 3110. Score of a String (Easy)
# https://leetcode.com/problems/score-of-a-string/
# Return the sum of the absolute differences between the ASCII
# values of every pair of adjacent characters in s.

class Solution:
    def scoreOfString(self, s: str) -> int:
        l = len(s) - 1
        ans = 0
        for i in range(0, l):
            ans += abs(ord(s[i]) - ord(s[i + 1]))
        return ans
