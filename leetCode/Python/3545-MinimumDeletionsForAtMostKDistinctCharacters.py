# 3545. Minimum Deletions for At Most K Distinct Characters (Easy)
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Delete some characters from s so that at most k distinct characters remain.
# Return the minimum number of deletions.

from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())  # how often each distinct letter appears
        # keep the k most frequent letters; delete every copy of the rarest others
        return sum(counts[:-k]) if len(counts) > k else 0
