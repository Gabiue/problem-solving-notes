# 2104. Sum of Subarray Ranges (Medium)
# https://leetcode.com/problems/sum-of-subarray-ranges/
# The range of a subarray is its largest element minus its smallest.
# Return the sum of the ranges of all subarrays of nums.

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            lo = hi = nums[i]  # min and max of nums[i..j], updated as j grows
            for j in range(i, len(nums)):
                lo, hi = min(lo, nums[j]), max(hi, nums[j])
                total += hi - lo
        return total
