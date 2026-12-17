# 3872. Longest Arithmetic Sequence After Changing At Most One Element (Medium)
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# You may replace at most one element of nums with any integer. Return the
# maximum length of a subarray whose consecutive differences are all equal.

class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        def runs(a):  # runs(a)[i]: longest arithmetic run ending at i
            L = [1] + [2] * (len(a) - 1)
            for i in range(2, len(a)):
                if a[i] - a[i - 1] == a[i - 1] - a[i - 2]:
                    L[i] = L[i - 1] + 1
            return L

        n = len(nums)
        L, R = runs(nums), runs(nums[::-1])[::-1]
        best = min(n, max(L) + 1)  # any run can grow by one by changing its neighbor
        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 0:  # nums[i] can become the exact middle value
                d = gap // 2
                left = L[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                right = R[i + 1] if i <= n - 3 and nums[i + 2] - nums[i + 1] == d else 1
                best = max(best, left + 1 + right)
        return best
