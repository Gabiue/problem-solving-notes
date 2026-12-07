# 2086. Minimum Number of Food Buckets to Feed the Hamsters (Medium)
# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Place buckets on empty cells ('.') so every hamster ('H') has one right next to it.
# Return the minimum number of buckets, or -1 if some hamster can never be fed.

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        buckets = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue  # already fed by the bucket on the left
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'  # right side first: it can also feed the next hamster
                buckets += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                buckets += 1
            else:
                return -1  # hamsters on both sides (or the edge): no room for a bucket
        return buckets
