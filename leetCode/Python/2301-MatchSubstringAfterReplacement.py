# 2301. Match Substring After Replacement (Hard)
# https://leetcode.com/problems/match-substring-after-replacement/
# Each character of sub may be replaced at most once using the given (old -> new) mappings.
# Return True if sub can be turned into a substring of s.

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {(old, new) for old, new in mappings}  # O(1) "can old become new?"
        m = len(sub)

        for i in range(len(s) - m + 1):  # every window of s with sub's length
            if all(c == t or (c, t) in allowed for c, t in zip(sub, s[i:i + m])):
                return True
        return False
