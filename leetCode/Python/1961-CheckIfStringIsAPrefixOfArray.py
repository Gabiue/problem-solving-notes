# 1961. Check If String Is a Prefix of Array (Easy)
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Return true if s equals the concatenation of the first k strings
# of words (for some k >= 1), word by word, with no partial words.

from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        built = ""
        for word in words:
            built += word
            if built == s:
                return True
            # already as long as s but different: adding more words can't fix it
            if len(built) >= len(s):
                return False
        return False
