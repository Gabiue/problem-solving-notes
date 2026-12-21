# 1255. Maximum Score Words Formed by Letters (Hard)
# https://leetcode.com/problems/maximum-score-words-formed-by-letters/
# Pick a subset of words (each word at most once) that can be spelled with the
# given letters, each letter usable once. A word's score is the sum of its letters'
# scores. Return the maximum total score.

class Solution:
    def maxScoreWords(self, words: list[str], letters: list[str], score: list[int]) -> int:
        count = [0] * 26  # how many of each letter are still available
        for ch in letters:
            count[ord(ch) - ord("a")] += 1

        def dfs(i: int) -> int:  # best score using words[i:]
            if i == len(words):
                return 0
            best = dfs(i + 1)  # option 1: skip words[i]

            # option 2: take words[i], if the remaining letters can spell it
            for ch in words[i]:
                count[ord(ch) - ord("a")] -= 1
            if min(count) >= 0:
                gained = sum(score[ord(ch) - ord("a")] for ch in words[i])
                best = max(best, gained + dfs(i + 1))
            for ch in words[i]:  # give the letters back (backtrack)
                count[ord(ch) - ord("a")] += 1
            return best

        return dfs(0)
