# 1796. Second Largest Digit in a String (Easy)
# https://leetcode.com/problems/second-largest-digit-in-a-string/
# Given a string of letters and digits, return its second largest
# distinct digit, or -1 if there isn't one.

class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1
        for c in s:
            if c.isdigit():
                d = int(c)
                if d > largest:
                    second = largest  # the old largest drops to second
                    largest = d
                elif second < d < largest:  # skips repeats of the largest
                    second = d

        return second
