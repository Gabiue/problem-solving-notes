# 2256. Minimum Average Difference (Medium)
# https://leetcode.com/problems/minimum-average-difference/
# For each index i, compare the floor average of nums[:i+1] with the floor average
# of nums[i+1:] (0 if empty). Return the index with the smallest absolute difference.

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0  # running sum of nums[:i+1]
        best_diff, best_i = float("inf"), 0

        for i in range(n):
            left += nums[i]
            right = total - left  # sum of what is left on the right side
            left_avg = left // (i + 1)
            right_avg = right // (n - i - 1) if i < n - 1 else 0  # empty right side averages to 0
            diff = abs(left_avg - right_avg)
            if diff < best_diff:  # strict <, so ties keep the smaller index
                best_diff, best_i = diff, i
        return best_i
