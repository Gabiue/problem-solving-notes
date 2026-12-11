# 3983. Subsequence After One Replacement (Medium)
# https://leetcode.com/problems/subsequence-after-one-replacement/
# Given strings s and t, you may replace at most one character of s
# with any lowercase letter. Return true if s can become a subsequence of t.

class Solution:
    def canBeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pre[i]: first free position in t after greedily matching s[:i] (left to right)
        pre = [m + 1] * (n + 1)
        pre[0] = j = 0
        for i, c in enumerate(s):
            while j < m and t[j] != c:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        # suf[i]: latest start in t where s[i:] still fits (matching right to left)
        suf = [-1] * (n + 1)
        suf[n] = j = m
        for i in range(n - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j

        # replace s[i]: left part ends before pre[i], right part starts at suf[i+1],
        # and we need at least one free slot of t between them for the new letter
        return any(pre[i] < suf[i + 1] for i in range(n))
