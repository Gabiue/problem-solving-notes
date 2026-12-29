# 2942. Find Words Containing Character (Easy)
# https://leetcode.com/problems/find-words-containing-character/
# Given a list of words and a character x.
# Return the indices of the words that contain x, in any order.

class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        return [i for i, w in enumerate(words) if x in w]
