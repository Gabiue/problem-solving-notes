# 2769. Find the Maximum Achievable Number (Easy)
# https://leetcode.com/problems/find-the-maximum-achievable-number/
# Each operation moves x by 1 and num by 1 at the same time, at most t times.
# Return the largest x that can be made equal to num.

class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        return num + 2 * t  # each operation closes the gap by 2: x goes down 1, num goes up 1
