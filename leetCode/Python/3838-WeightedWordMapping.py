# 3838. Weighted Word Mapping (Easy)
# https://leetcode.com/problems/weighted-word-mapping/
# A word's weight is the sum of weights[c] over its letters.
# Map weight % 26 to a letter in reverse order (0 -> 'z', ..., 25 -> 'a').
# Return the mapped letters of all words concatenated in order.

class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        res = []
        for w in words:
            total = sum(weights[ord(c) - ord('a')] for c in w)
            res.append(chr(ord('z') - total % 26))  # 0 -> 'z', 25 -> 'a'
        return ''.join(res)
