# 3945. Digit Frequency Score (Easy)
# https://leetcode.com/problems/digit-frequency-score/
# The score of n is the sum of d * freq(d) over all distinct digits d of n,
# where freq(d) is how many times d appears in n. Return the score.

from collections import Counter

class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        total = 0
        dict_n = Counter(str(n))

        for digito, qtd in dict_n.items():
            total += int(digito) * qtd
        return total
