# 3732. Maximum Product of Three Elements After One Replacement (Medium)
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Replace exactly one element with any integer in [-10^5, 10^5], then return
# the maximum product of three elements at distinct indices.

from heapq import nlargest

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # the replaced value is +-10^5 with whatever sign makes the product positive,
        # so only the magnitudes of the other two elements matter
        a, b = nlargest(2, map(abs, nums))
        return a * b * 10**5
