# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element (Medium)
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# You may replace at most one element of nums with any integer.
# Return the length of the longest non-decreasing subarray you can get.

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [1] * n  # longest non-decreasing run ending at i
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1
        suf = [1] * n  # longest non-decreasing run starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suf[i] = suf[i + 1] + 1

        best = max(pref)
        for i in range(n):
            # replace nums[i]: extend the run on the left, the run on the right, or join both
            if i > 0:
                best = max(best, pref[i - 1] + 1)
            if i < n - 1:
                best = max(best, suf[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                best = max(best, pref[i - 1] + 1 + suf[i + 1])
        return best
