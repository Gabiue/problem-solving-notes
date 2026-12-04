# 3884. First Matching Character From Both Ends (Easy)
# https://leetcode.com/problems/first-matching-character-from-both-ends/
# Return the smallest index i where s[i] == s[n - i - 1], or -1 if none exists.

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(len(s)):
            if s[i] == s[n - i - 1]:
                return i

        return -1
