# 3500. Minimum Cost to Divide Array Into Subarrays (Hard)
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Split nums into subarrays; the i-th one, nums[l..r], costs
# (prefix sum of nums up to r + k * i) * (sum of cost[l..r]). Return the minimum total.

from itertools import accumulate

class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pn = [0, *accumulate(nums)]  # pn[r] = nums[0] + ... + nums[r-1]
        pc = [0, *accumulate(cost)]  # pc[r] = cost[0] + ... + cost[r-1]

        # k * i * cost(segment) summed over all segments equals
        # k * (cost from each segment's start to the end), so i drops out.
        # dp[r]: min cost to split nums[0..r-1]; the last segment is nums[l..r-1].
        dp = [0] * (n + 1)
        for r in range(1, n + 1):
            dp[r] = min(dp[l] + pn[r] * (pc[r] - pc[l]) + k * (pc[n] - pc[l]) for l in range(r))
        return dp[n]
