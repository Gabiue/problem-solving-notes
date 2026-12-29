# 1863. Sum of All Subset XOR Totals (Easy)
# https://leetcode.com/problems/sum-of-all-subset-xor-totals/
# The XOR total of an array is the XOR of all its elements (0 if empty).
# Return the sum of the XOR totals of every subset of nums.

class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        total_or = 0
        for x in nums:
            total_or |= x
        # each bit present in some number is set in exactly half of the 2^n subsets
        return total_or << (len(nums) - 1)
