# 3190. Find Minimum Operations to Make All Elements Divisible by Three (Easy)
# https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/
# In one operation, add or subtract 1 from any element of nums.
# Return the minimum number of operations to make every element divisible by 3.

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # remainder 1 -> subtract 1, remainder 2 -> add 1: one operation each
        return sum(1 for x in nums if x % 3 != 0)
